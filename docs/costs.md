# Cost and capacity assessment

## Reference hardware and deployment options

The case study assumes that a Pi 3B, Pi 4B 4 GB, Pi 5 8 GB and Samsung S10+ are available. No purchase is assumed in the cost model. Comparable supported hardware can be substituted; measure actual capacity and include accessories, storage and cooling if purchasing. Availability does not imply that all devices should run continuously.

| Configuration | Additional capital if equipped | API fees | Illustrative incremental power |
| --- | --- | --- | --- |
| Existing Sentinel only | GBP 0 | GBP 0 | None relative to existing setup |
| Add Cortex (Pi 4) | GBP 0 | GBP 0 for offline lab | 4-8 W |
| Add Athena (Pi 5) | GBP 0 | GBP 0 for local inference | 4-10 W |
| Both additional Pis continuously | GBP 0 | GBP 0 locally | 8-18 W |
| Cloud provider for exceptional tasks | No additional inference host required | Usage-based or eligible allowance | Host-dependent |

Electricity formula: monthly GBP = watts / 1000 x 24 x 30 x tariff GBP/kWh. At an illustrative GBP 0.26/kWh, the two additional hosts consuming 8-18 W together add GBP 1.50-3.37 per 30 days. If Athena is on for two hours per day at 10 W, its incremental energy cost is about GBP 0.16/month; idle or standby power outside that window is excluded. These are scenarios, not measured consumption or current tariff quotes. Existing phone, broadband, mobile contract, subscription, labour, taxes and accessory replacement are excluded.

## Inference choices

| Option | Trade-off |
| --- | --- |
| Deterministic Python / no LLM | Predictable and low-cost for filtering and bounded repair decisions |
| llama.cpp on Athena or compatible substitute | No per-token fees; memory, CPU and thermal constraints |
| Google Gemini or Groq free tier | Quotas, provider terms, availability and privacy restrictions |
| OpenAI API | Usage-based; eligible subscription-linked credit may require activation and separate billing |

Check official [OpenAI pricing](https://openai.com/api/pricing/), [credit eligibility](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions), [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing), [Groq limits](https://console.groq.com/docs/rate-limits) and [llama.cpp](https://github.com/ggml-org/llama.cpp) before using a provider. A ChatGPT subscription should not be assumed to include unlimited API access. Treat a credit grant and free tiers as conditional, not permanent. Do not send raw browsing logs. The offline lab uses no API.

Illustrative calculation: 100 requests/day x 30 days x (1,500 input tokens x USD 0.10/million + 300 output tokens x USD 0.50/million) = USD 0.90/month before credits, taxes or other billable tokens/tools. Rates are hypothetical, not a quoted model price. Include hidden reasoning/output tokens if billable and impose application-side call limits and a budget ceiling.

## Capacity decision

The role separation allows a 4 GB control host to serve lightweight orchestration while an 8 GB inference host handles small quantised models. These capacities are reference choices, not measured throughput. Model weights, KV cache, OS and concurrent requests must fit available memory. Benchmark representative prompts, prompt processing, output speed, peak memory, thermal behaviour and power before selecting a model or increasing concurrency. If a larger or faster model is required, compare a mini PC, workstation or cloud service rather than mandating a Pi. The design avoids pooling RAM across networked devices and avoids AI calls on the DNS path.

The operating decision is to keep the existing baseline running and activate additional compute only when it provides demonstrable value. This achieves the minimum cost without preventing the full architecture from being reproduced by another operator.
