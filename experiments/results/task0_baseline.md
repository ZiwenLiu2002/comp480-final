## Task 0 — variant `baseline` (mean ± sd over repetitions)

### balanced-batch

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 5 | 5/5 | 0 ± 0 | 5851 ± 0 | 717 ± 69 | 13.5 ± 0.4 | 5.0 ± 0.0 | 0 | - |
| deepseek/deepseek-v4-flash-0731 | 5 | 5/5 | 3430 ± 343 | 4971 ± 97 | 696 ± 27 | 12.7 ± 2.0 | 5.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 5 | 4/5 | 0 ± 0 | 2385 ± 325 | 309 ± 40 | 13.6 ± 0.9 | 5.8 ± 0.4 | 1 | 1× verifier: partition is not the canonical optimum |

### ranked-choice

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 5 | 5/5 | 0 ± 0 | 1918 ± 0 | 434 ± 35 | 7.6 ± 1.3 | 2.0 ± 0.0 | 0 | - |
| deepseek/deepseek-v4-flash-0731 | 5 | 5/5 | 819 ± 334 | 1588 ± 11 | 221 ± 8 | 5.9 ± 0.5 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 5 | 5/5 | 0 ± 0 | 617 ± 0 | 113 ± 27 | 5.7 ± 0.3 | 2.0 ± 0.0 | 0 | - |

### ipv4-subnets

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 5 | 5/5 | 0 ± 0 | 1914 ± 0 | 270 ± 10 | 6.6 ± 0.1 | 2.0 ± 0.0 | 0 | - |
| deepseek/deepseek-v4-flash-0731 | 5 | 5/5 | 922 ± 140 | 1588 ± 86 | 265 ± 28 | 6.0 ± 0.2 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 5 | 5/5 | 0 ± 0 | 672 ± 0 | 142 ± 9 | 5.8 ± 0.1 | 2.0 ± 0.0 | 0 | - |

### protocol-trace

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 5 | 2/5 | 0 ± 0 | 2140 ± 1 | 406 ± 28 | 7.7 ± 0.5 | 2.0 ± 0.0 | 3 | 3× input_parsing: task arguments differ from the prompt in: trace |
| deepseek/deepseek-v4-flash-0731 | 5 | 5/5 | 1024 ± 0 | 1886 ± 29 | 349 ± 39 | 6.2 ± 0.5 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 5 | 5/5 | 0 ± 0 | 660 ± 0 | 120 ± 3 | 5.9 ± 0.2 | 2.0 ± 0.0 | 0 | - |

### league

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 5 | 5/5 | 0 ± 0 | 2341 ± 63 | 437 ± 30 | 7.3 ± 0.4 | 2.0 ± 0.0 | 1 | - |
| deepseek/deepseek-v4-flash-0731 | 5 | 5/5 | 922 ± 428 | 1893 ± 86 | 331 ± 17 | 7.0 ± 0.6 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 5 | 5/5 | 0 ± 0 | 792 ± 0 | 138 ± 3 | 6.0 ± 0.2 | 2.0 ± 0.0 | 0 | - |
