# Distributed reference deployment

This runbook reproduces the documented reference topology in stages. It uses independently available upstream services and a small simulated agent lab. It is not an installer for a production AI phone. Complete each stage's validation before the next; skip optional compute if the baseline is sufficient.

## 1. Inventory and provisioning

Use [inventory example](../examples/inventory.example.json) as a role map. Replace all TEST-NET example addresses privately. No script depends on Pi board models or the example hostnames. Use a supported Linux distribution, 64-bit where appropriate for inference, current security updates, suitable power supplies, reliable storage and cooling. For the Pi 5, use a suitable USB-C power supply and active cooling for sustained workloads. Confirm OS architecture, RAM and free storage:

```sh
cat /etc/os-release
uname -m
free -h
df -h /
```

Use Raspberry Pi Imager for Pi devices or your OS's standard installer for alternatives. Configure unique hostnames and user accounts, SSH public keys, private LAN addresses or DHCP reservations, and local console recovery. Do not reimage the working Sentinel. The [baseline guide](deployment.md) handles both adoption and fresh DNS deployment. Run B01-B09 as appropriate before adding nodes.

## 2. Cortex: reproduce the controller lab

On the Pi 4 or any Python 3.10+ host, install Python and Git through its package manager. For Debian-family Linux:

```sh
sudo apt update
sudo apt install python3 git
python3 --version
```

Transfer or clone this repository after publication, enter its root directory and run:

```sh
python3 scripts/check_repository.py
python3 -m unittest discover -s tests -v
python3 -m lab.nexus_lab
```

The last command prints an explicitly simulated scenario covering the four agents. Start the interactive lab with:

```sh
python3 -m lab.nexus_lab --interactive
```

Try these commands in sequence (all state is simulated and held in memory):

```text
status
block example.org
approve
check example.org
unblock example.org
approve
scan ads.example.org
scan unknown.example.org
fault
repair
model off
check example.org
quit
```

The model availability flag illustrates routing separation; this lab does not call any model. The `fault` command only changes a synthetic service flag. No service, DNS configuration, host or credential is touched. Quit to reset state. See [lab README](../lab/README.md) for expected behaviours and limitations.

## 3. Nexus: phone-first access

Use the Samsung's browser for the live Pi-hole dashboard over a trusted LAN or private overlay, following [deployment](deployment.md). If you want to interact with the Cortex lab from the phone, install [Termux](https://github.com/termux/termux-app) from one of its supported distribution channels and keep add-ons from the same signing source. In Termux:

```sh
pkg update
pkg install openssh
ssh-keygen -t ed25519
```

Protect the private key; add only the public key to the authorised Cortex user's `~/.ssh/authorized_keys` using an existing trusted admin session or local console. Verify the host key fingerprint through a trusted source, then connect (substitute the real user and private address):

```sh
ssh YOUR_USER@YOUR_CORTEX_IP
cd /path/to/nexus-mobile-security
python3 -m lab.nexus_lab --interactive
```

This provides an interactive mobile reference demonstration without Android rooting or keeping a server alive in the phone's background. It is not a native app. Live DNS administration remains separate. For off-LAN access, follow the [private networking extension](extensions.md); never expose SSH or the DNS dashboard to the public internet.

## 4. Athena: optional independent local inference

Use a 64-bit supported Linux host with sufficient free storage and memory. This step is optional and does not integrate the model into the lab. A small instruction-tuned GGUF model (for example a quantised 1-3B model compatible with the selected llama.cpp release) is a sensible initial capacity test. Verify model provenance, licence and checksum. The exact model is deliberately configurable. Do not download several large models before measuring available RAM and performance.

On a Debian-family host:

```sh
sudo apt update
sudo apt install git cmake build-essential libcurl4-openssl-dev curl
git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
```

Select a reviewed release tag/commit from the upstream project and record it; do not blindly upgrade the reference host. The following uses a placeholder for that selected revision:

```sh
git checkout YOUR_REVIEWED_TAG_OR_COMMIT
git rev-parse HEAD
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --target llama-server -j 2
```

Consult the matching [build guide](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md) and [server guide](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) if dependencies or flags differ. Place your verified GGUF model in a private model directory, and substitute its actual path:

```sh
./build/bin/llama-server -m /path/to/model.gguf -c 2048 --host 127.0.0.1 --port 8080
```

Keep the server on loopback. Do not enable agent tools or expose an unauthenticated model endpoint. In a second local session:

```sh
curl --fail http://127.0.0.1:8080/health
curl --fail --max-time 120 http://127.0.0.1:8080/completion \
  -H 'Content-Type: application/json' \
  -d '{"prompt":"Classify a synthetic unknown domain. Explain why its name alone is insufficient evidence.","n_predict":64}'
```

Wait for the model health endpoint to report readiness before the completion request. Record model identifier, quantisation, context, time, peak memory and temperature from actual measurements; do not infer benchmarks from board specifications. A model's output is advisory and may be wrong.

From Cortex, establish an SSH tunnel to Athena (host keys and public-key access must already be configured):

```sh
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:18080:127.0.0.1:8080 YOUR_USER@YOUR_ATHENA_IP
```

In a separate Cortex session run `curl --fail http://127.0.0.1:18080/health`. This demonstrates that an independent model host can be reached without opening a public or LAN-wide model port. Close the tunnel and stop the foreground model server when done. If the model or tunnel fails, the offline lab and live manual DNS continue independently. For a managed always-on deployment, use an authenticated service identity, restricted network path and monitored service; no such system service is installed by this repository.

## 5. Integration boundary and operational handover

The lab is complete as a software demonstration; a production adapter is a separate engineering deliverable. Before enabling live actions, implement the [interface contract](interface-contract.md), validate against the installed Pi-hole version's `/api/docs`, enforce authentication and least privilege, restrict commands, persist expiry/audit state and run isolated tests A01-A07. Hunter's evidence-backed classification must not write rules directly. Do not connect an unrestricted LLM to SSH or a Pi-hole admin session.

To keep the reference hardware interchangeable, configure service URLs and role-to-host mapping externally; keep credentials out of the inventory. Start with one active queue and measure memory, inference latency and availability before adding concurrency. A phone and Pi-hole alone remain the supported minimum topology. For cloud alternatives and operating costs see [costs](costs.md). For maintenance and rollback see [operations](operations.md).
