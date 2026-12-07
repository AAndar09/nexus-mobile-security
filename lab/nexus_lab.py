"""Offline, deterministic teaching lab. Never accesses a network, model or shell."""

import argparse
import re
from dataclasses import dataclass, field

LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", re.ASCII)
# Synthetic catalogue. This is not an advertising or threat intelligence feed.
CATALOGUE = {"ads.example.org": "advertising", "www.example.org": "essential"}


def domain_name(value: str) -> str:
    """Validate a deliberately narrow ASCII exact-domain scope for the lab."""
    name = value.lower()
    if len(name) > 253 or len(name.split(".")) < 2 or not all(
        LABEL.fullmatch(label) for label in name.split(".")
    ) or name.split(".")[-1].isdigit():
        raise ValueError("Use an exact ASCII domain, not a URL, IP, wildcard or command.")
    return name


@dataclass(frozen=True)
class Proposal:
    action: str
    domain: str
    scope: str = "synthetic-test-client"


@dataclass
class SimulatedDNS:
    """Isolated fake backend. No live DNS implementation."""

    blocked: set[str] = field(default_factory=set)
    healthy: bool = True

    def check(self, domain: str) -> str:
        if not self.healthy:
            return "unavailable"
        return "blocked" if domain in self.blocked else "allowed"


@dataclass
class NexusLab:
    dns: SimulatedDNS = field(default_factory=SimulatedDNS)
    pending: Proposal | None = None
    audit: list[str] = field(default_factory=list)
    repair_attempted: bool = False
    model_available: bool = True

    def guardian_propose(self, action: str, raw: str) -> str:
        if action not in {"block", "unblock"}:
            raise ValueError("Unsupported rule operation.")
        domain = domain_name(raw)
        if self.pending is not None:
            return "Guardian: resolve the pending proposal first (approve or reject)."
        self.pending = Proposal(action, domain)
        return f"Guardian: proposed {action} {domain} for synthetic-test-client; approve or reject."

    def approve(self) -> str:
        if self.pending is None:
            return "Guardian: no pending proposal."
        proposal = self.pending
        self.pending = None
        if proposal.scope != "synthetic-test-client" or proposal.action not in {"block", "unblock"}:
            return "Guardian: denied unsupported scope or action."
        domain = domain_name(proposal.domain)
        if not self.dns.healthy:
            return "Guardian: failed; simulated DNS unavailable; no rule changed."
        before = domain in self.dns.blocked
        if proposal.action == "block":
            self.dns.blocked.add(domain)
            expected = "blocked"
        else:
            self.dns.blocked.discard(domain)
            expected = "allowed"
        if self.dns.check(domain) != expected:
            if before:
                self.dns.blocked.add(domain)
            else:
                self.dns.blocked.discard(domain)
            self.audit.append("simulated rule verification failed; restored prior state")
            return "Guardian: failed verification; simulated change rolled back."
        self.audit.append(f"{proposal.action} {domain}: verified in simulation")
        return f"Guardian: {domain} is {expected} in the simulated backend."

    def hunter_scan(self, raw: str) -> str:
        domain = domain_name(raw)
        evidence = CATALOGUE.get(domain)
        if evidence == "advertising":
            return f"Hunter: {domain} is an advertising candidate (synthetic catalogue match); review only."
        if evidence == "essential":
            return f"Hunter: {domain} is essential in the synthetic catalogue; no rule proposed."
        if not self.model_available:
            return f"Hunter: {domain} is unknown; optional inference unavailable; no change."
        return f"Hunter: {domain} is unknown; domain name alone is insufficient; no change."

    def mechanic_repair(self) -> str:
        if self.dns.healthy:
            return "Mechanic: simulated service healthy; no action."
        if self.repair_attempted:
            return "Mechanic: repeat fault; escalate to operator, no restart loop."
        self.repair_attempted = True
        # Deliberately synthetic effect, not a real restart or SSH command.
        self.dns.healthy = True
        self.audit.append("simulated restart: service healthy")
        return "Mechanic: simulated bounded restart verified; service healthy."

    def dispatch(self, text: str) -> str:
        """Commander routes an exact small grammar; unknown input is inert."""
        parts = text.strip().split()
        if not parts:
            return "Commander: enter help for commands."
        command = parts[0].lower()
        args = parts[1:]
        try:
            if command in {"block", "unblock"} and len(args) == 1:
                return self.guardian_propose(command, args[0])
            if command == "approve" and not args:
                return self.approve()
            if command == "reject" and not args:
                self.pending = None
                return "Guardian: pending proposal cleared; no change."
            if command == "check" and len(args) == 1:
                domain = domain_name(args[0])
                return f"Guardian: {domain} is {self.dns.check(domain)} in simulation."
            if command == "scan" and len(args) == 1:
                return self.hunter_scan(args[0])
            if command == "fault" and not args:
                self.dns.healthy = False
                return "Lab: simulated service fault injected."
            if command == "repair" and not args:
                return self.mechanic_repair()
            if command == "model" and len(args) == 1 and args[0] in {"on", "off"}:
                self.model_available = args[0] == "on"
                return f"Commander: simulated inference availability {args[0]}."
            if command == "status" and not args:
                health = "healthy" if self.dns.healthy else "unavailable"
                model = "available" if self.model_available else "unavailable"
                return (f"Commander: DNS {health}; model flag {model}; "
                        f"{len(self.dns.blocked)} simulated blocked domain(s).")
            if command == "audit" and not args:
                return "Lab audit: " + ("; ".join(self.audit) or "no changes")
            if command == "help" and not args:
                return ("Commander: status | block DOMAIN | unblock DOMAIN | approve | reject | "
                        "check DOMAIN | scan DOMAIN | fault | repair | model on/off | audit | quit")
        except ValueError as exc:
            return f"Commander: rejected input: {exc}"
        return "Commander: unsupported command or arguments; no action."


SCENARIO = (
    "status", "block example.org", "check example.org", "approve",
    "check example.org", "unblock example.org", "approve", "check example.org",
    "scan ads.example.org", "scan www.example.org", "scan unknown.example.org",
    "fault", "repair", "model off", "check example.org", "audit",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--interactive", action="store_true", help="Enter commands in the local simulation")
    args = parser.parse_args()
    lab = NexusLab()
    print("NEXUS OFFLINE LAB - synthetic data and simulated effects only")
    if args.interactive:
        print(lab.dispatch("help"))
        while True:
            try:
                command = input("nexus> ")
            except (EOFError, KeyboardInterrupt):
                print("\nLab ended; no live changes.")
                return
            if command.strip().lower() == "quit":
                return
            print(lab.dispatch(command))
    else:
        for command in SCENARIO:
            print(f"> {command}\n{lab.dispatch(command)}")


if __name__ == "__main__":
    main()
