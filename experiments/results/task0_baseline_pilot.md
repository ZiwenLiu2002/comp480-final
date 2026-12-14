## Task 0 — variant `baseline` (mean ± sd over repetitions)

### balanced-batch

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 3 | 3/3 | 0 ± 0 | 5851 ± 0 | 691 ± 25 | 13.5 ± 0.3 | 5.0 ± 0.0 | 0 | - |
| deepseek/deepseek-v4-flash-0731 | 3 | 3/3 | 853 ± 296 | 5126 ± 47 | 757 ± 42 | 12.8 ± 1.4 | 5.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 3 | 3/3 | 0 ± 0 | 2246 ± 642 | 294 ± 59 | 12.9 ± 1.4 | 5.7 ± 0.6 | 0 | - |

### ranked-choice

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 3 | 3/3 | 0 ± 0 | 1918 ± 0 | 473 ± 52 | 7.8 ± 0.9 | 2.0 ± 0.0 | 0 | - |
| deepseek/deepseek-v4-flash-0731 | 3 | 3/3 | 683 ± 296 | 1523 ± 66 | 256 ± 27 | 6.4 ± 0.4 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 3 | 3/3 | 0 ± 0 | 617 ± 0 | 114 ± 35 | 6.3 ± 0.4 | 2.0 ± 0.0 | 0 | - |

### ipv4-subnets

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 3 | 3/3 | 0 ± 0 | 1914 ± 0 | 315 ± 20 | 6.8 ± 0.3 | 2.0 ± 0.0 | 0 | - |
| deepseek/deepseek-v4-flash-0731 | 3 | 3/3 | 683 ± 591 | 1496 ± 112 | 242 ± 39 | 6.3 ± 0.5 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 3 | 3/3 | 0 ± 0 | 672 ± 0 | 143 ± 5 | 5.9 ± 0.4 | 2.0 ± 0.0 | 0 | - |

### protocol-trace

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 3 | 1/3 | 0 ± 0 | 2140 ± 1 | 414 ± 29 | 6.9 ± 0.2 | 2.0 ± 0.0 | 2 | 2× input_parsing: task arguments differ from the prompt in: trace |
| deepseek/deepseek-v4-flash-0731 | 3 | 3/3 | 683 ± 296 | 1827 ± 48 | 302 ± 15 | 6.5 ± 0.3 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 3 | 3/3 | 0 ± 0 | 660 ± 0 | 122 ± 3 | 5.9 ± 0.3 | 2.0 ± 0.0 | 0 | - |

### league

| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |
|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | 3 | 3/3 | 0 ± 0 | 2360 ± 81 | 445 ± 42 | 6.9 ± 0.5 | 2.0 ± 0.0 | 1 | - |
| deepseek/deepseek-v4-flash-0731 | 3 | 3/3 | 853 ± 391 | 1992 ± 47 | 357 ± 15 | 6.4 ± 0.4 | 2.0 ± 0.0 | 0 | - |
| google/gemini-3.5-flash-lite | 3 | 3/3 | 0 ± 0 | 792 ± 0 | 135 ± 8 | 6.0 ± 0.6 | 2.0 ± 0.0 | 0 | - |
