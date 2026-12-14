# Harness variants vs. baseline (same model, same inputs, same settings)

Tokens = input + output tokens over every model call of a run (the chat's and an agent task's inner agent's). Warm latency leaves out repetition 1, which for B launches the plugin process. Change = variant mean / baseline mean - 1, within the same model.

## Per model, all five tasks pooled

| Model | Variant | Success | Tokens / run | Δ tokens | Model calls / run | Latency (s) | Δ latency | Warm latency (s) | Δ warm | Cost / run ($) |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | Baseline | 22/25 | 3286 ± 1688 | +0% | 2.6 ± 1.2 | 8.5 ± 2.7 | +0% | 8.5 ± 2.7 | +0% | 0.00037 |
| anthropic/claude-haiku-5.5 | A: finish on verified | 25/25 | 2037 ± 1798 | -38% | 1.6 ± 1.2 | 7.3 ± 3.0 | -14% | 7.3 ± 3.0 | -14% | 0.00019 |
| anthropic/claude-haiku-5.5 | B: reuse plugin process | 22/25 | 3284 ± 1660 | -0% | 2.6 ± 1.2 | 6.7 ± 3.6 | -21% | 6.3 ± 3.7 | -26% | 0.00038 |
| anthropic/claude-haiku-5.5 | A + B | 24/25 | 1965 ± 1795 | -40% | 1.6 ± 1.2 | 5.5 ± 3.8 | -35% | 5.1 ± 3.9 | -40% | 0.00018 |
| deepseek/deepseek-v4-flash-0731 | Baseline | 25/25 | 2758 ± 1498 | +0% | 2.6 ± 1.2 | 7.6 ± 2.8 | +0% | 7.3 ± 2.4 | +0% | 0.00015 |
| deepseek/deepseek-v4-flash-0731 | A: finish on verified | 25/25 | 1657 ± 1552 | -40% | 1.6 ± 1.2 | 6.8 ± 2.8 | -10% | 6.7 ± 2.7 | -9% | 0.00008 |
| deepseek/deepseek-v4-flash-0731 | B: reuse plugin process | 25/25 | 2760 ± 1508 | +0% | 2.6 ± 1.2 | 5.8 ± 3.8 | -23% | 5.3 ± 3.9 | -27% | 0.00015 |
| deepseek/deepseek-v4-flash-0731 | A + B | 25/25 | 1705 ± 1601 | -38% | 1.6 ± 1.2 | 5.3 ± 3.8 | -30% | 4.8 ± 3.8 | -35% | 0.00008 |
| google/gemini-3.5-flash-lite | Baseline | 24/25 | 1189 ± 784 | +0% | 2.8 ± 1.6 | 7.4 ± 3.2 | +0% | 7.3 ± 3.1 | +0% | 0.00051 |
| google/gemini-3.5-flash-lite | A: finish on verified | 25/25 | 747 ± 811 | -37% | 1.7 ± 1.5 | 6.6 ± 3.4 | -11% | 6.5 ± 3.5 | -11% | 0.00027 |
| google/gemini-3.5-flash-lite | B: reuse plugin process | 24/25 | 1130 ± 661 | -5% | 2.6 ± 1.3 | 5.7 ± 3.8 | -23% | 5.3 ± 4.0 | -27% | 0.00051 |
| google/gemini-3.5-flash-lite | A + B | 23/25 | 711 ± 706 | -40% | 1.8 ± 1.6 | 5.3 ± 4.2 | -29% | 4.7 ± 4.2 | -35% | 0.00029 |

## balanced-batch

| Model | Variant | Success | Input tokens | Output tokens | Cached tokens | Δ tokens | Model calls | Latency (s) | Warm latency (s) | Δ warm |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | Baseline | 5/5 | 5851 ± 0 | 717 ± 69 | 0 ± 0 | +0% | 5.0 ± 0.0 | 13.5 ± 0.4 | 13.6 ± 0.4 | +0% |
| anthropic/claude-haiku-5.5 | A: finish on verified | 5/5 | 4837 ± 0 | 641 ± 30 | 0 ± 0 | -17% | 4.0 ± 0.0 | 13.0 ± 0.6 | 13.1 ± 0.6 | -4% |
| anthropic/claude-haiku-5.5 | B: reuse plugin process | 5/5 | 5851 ± 0 | 666 ± 9 | 0 ± 0 | -1% | 5.0 ± 0.0 | 13.6 ± 0.5 | 13.6 ± 0.6 | -0% |
| anthropic/claude-haiku-5.5 | A + B | 5/5 | 4837 ± 0 | 634 ± 22 | 0 ± 0 | -17% | 4.0 ± 0.0 | 12.7 ± 0.2 | 12.7 ± 0.2 | -7% |
| deepseek/deepseek-v4-flash-0731 | Baseline | 5/5 | 4971 ± 97 | 696 ± 27 | 3430 ± 343 | +0% | 5.0 ± 0.0 | 12.7 ± 2.0 | 11.8 ± 0.5 | +0% |
| deepseek/deepseek-v4-flash-0731 | A: finish on verified | 5/5 | 4012 ± 76 | 680 ± 52 | 2816 ± 362 | -17% | 4.0 ± 0.0 | 12.3 ± 0.8 | 11.9 ± 0.3 | +1% |
| deepseek/deepseek-v4-flash-0731 | B: reuse plugin process | 5/5 | 4967 ± 131 | 717 ± 21 | 2970 ± 738 | +0% | 5.0 ± 0.0 | 12.8 ± 1.5 | 12.8 ± 1.8 | +8% |
| deepseek/deepseek-v4-flash-0731 | A + B | 5/5 | 4122 ± 74 | 709 ± 74 | 2765 ± 214 | -15% | 4.0 ± 0.0 | 12.3 ± 1.0 | 12.0 ± 0.9 | +1% |
| google/gemini-3.5-flash-lite | Baseline | 4/5 | 2385 ± 325 | 309 ± 40 | 0 ± 0 | +0% | 5.8 ± 0.4 | 13.6 ± 0.9 | 13.4 ± 0.9 | +0% |
| google/gemini-3.5-flash-lite | A: finish on verified | 5/5 | 2016 ± 578 | 240 ± 49 | 0 ± 0 | -16% | 4.6 ± 0.5 | 13.1 ± 1.3 | 13.2 ± 1.5 | -2% |
| google/gemini-3.5-flash-lite | B: reuse plugin process | 4/5 | 2142 ± 269 | 254 ± 35 | 0 ± 0 | -11% | 5.2 ± 0.4 | 12.9 ± 1.1 | 13.0 ± 1.2 | -3% |
| google/gemini-3.5-flash-lite | A + B | 3/5 | 1834 ± 200 | 242 ± 63 | 0 ± 0 | -23% | 4.8 ± 1.1 | 13.0 ± 2.2 | 12.7 ± 2.3 | -5% |

## ranked-choice

| Model | Variant | Success | Input tokens | Output tokens | Cached tokens | Δ tokens | Model calls | Latency (s) | Warm latency (s) | Δ warm |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | Baseline | 5/5 | 1918 ± 0 | 434 ± 35 | 0 ± 0 | +0% | 2.0 ± 0.0 | 7.6 ± 1.3 | 7.7 ± 1.4 | +0% |
| anthropic/claude-haiku-5.5 | A: finish on verified | 5/5 | 815 ± 0 | 135 ± 0 | 0 ± 0 | -60% | 1.0 ± 0.0 | 5.7 ± 0.4 | 5.8 ± 0.4 | -25% |
| anthropic/claude-haiku-5.5 | B: reuse plugin process | 5/5 | 1918 ± 0 | 446 ± 23 | 0 ± 0 | +1% | 2.0 ± 0.0 | 5.3 ± 1.0 | 4.8 ± 0.1 | -37% |
| anthropic/claude-haiku-5.5 | A + B | 5/5 | 815 ± 0 | 135 ± 0 | 0 ± 0 | -60% | 1.0 ± 0.0 | 3.2 ± 1.2 | 2.7 ± 0.1 | -65% |
| deepseek/deepseek-v4-flash-0731 | Baseline | 5/5 | 1588 ± 11 | 221 ± 8 | 819 ± 334 | +0% | 2.0 ± 0.0 | 5.9 ± 0.5 | 5.9 ± 0.6 | +0% |
| deepseek/deepseek-v4-flash-0731 | A: finish on verified | 5/5 | 657 ± 1 | 143 ± 12 | 154 ± 229 | -56% | 1.0 ± 0.0 | 5.5 ± 0.5 | 5.3 ± 0.3 | -11% |
| deepseek/deepseek-v4-flash-0731 | B: reuse plugin process | 5/5 | 1596 ± 2 | 237 ± 23 | 1075 ± 334 | +1% | 2.0 ± 0.0 | 3.7 ± 1.1 | 3.3 ± 0.3 | -45% |
| deepseek/deepseek-v4-flash-0731 | A + B | 5/5 | 625 ± 42 | 151 ± 26 | 205 ± 280 | -57% | 1.0 ± 0.0 | 3.4 ± 1.4 | 2.8 ± 0.2 | -53% |
| google/gemini-3.5-flash-lite | Baseline | 5/5 | 617 ± 0 | 113 ± 27 | 0 ± 0 | +0% | 2.0 ± 0.0 | 5.7 ± 0.3 | 5.7 ± 0.4 | +0% |
| google/gemini-3.5-flash-lite | A: finish on verified | 5/5 | 268 ± 0 | 67 ± 0 | 0 ± 0 | -54% | 1.0 ± 0.0 | 5.1 ± 0.3 | 5.1 ± 0.2 | -10% |
| google/gemini-3.5-flash-lite | B: reuse plugin process | 5/5 | 617 ± 0 | 123 ± 25 | 0 ± 0 | +1% | 2.0 ± 0.0 | 3.8 ± 1.0 | 3.3 ± 0.1 | -41% |
| google/gemini-3.5-flash-lite | A + B | 5/5 | 268 ± 0 | 67 ± 0 | 0 ± 0 | -54% | 1.0 ± 0.0 | 3.3 ± 1.2 | 2.8 ± 0.1 | -50% |

## ipv4-subnets

| Model | Variant | Success | Input tokens | Output tokens | Cached tokens | Δ tokens | Model calls | Latency (s) | Warm latency (s) | Δ warm |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | Baseline | 5/5 | 1914 ± 0 | 270 ± 10 | 0 ± 0 | +0% | 2.0 ± 0.0 | 6.6 ± 0.1 | 6.5 ± 0.1 | +0% |
| anthropic/claude-haiku-5.5 | A: finish on verified | 5/5 | 827 ± 0 | 124 ± 0 | 0 ± 0 | -56% | 1.0 ± 0.0 | 5.2 ± 0.2 | 5.2 ± 0.2 | -20% |
| anthropic/claude-haiku-5.5 | B: reuse plugin process | 5/5 | 1914 ± 0 | 304 ± 30 | 0 ± 0 | +2% | 2.0 ± 0.0 | 4.7 ± 1.2 | 4.2 ± 0.1 | -36% |
| anthropic/claude-haiku-5.5 | A + B | 5/5 | 827 ± 0 | 124 ± 0 | 0 ± 0 | -56% | 1.0 ± 0.0 | 3.3 ± 1.4 | 2.7 ± 0.1 | -59% |
| deepseek/deepseek-v4-flash-0731 | Baseline | 5/5 | 1588 ± 86 | 265 ± 28 | 922 ± 140 | +0% | 2.0 ± 0.0 | 6.0 ± 0.2 | 6.0 ± 0.2 | +0% |
| deepseek/deepseek-v4-flash-0731 | A: finish on verified | 5/5 | 652 ± 35 | 171 ± 16 | 410 ± 229 | -56% | 1.0 ± 0.0 | 5.2 ± 0.3 | 5.2 ± 0.4 | -12% |
| deepseek/deepseek-v4-flash-0731 | B: reuse plugin process | 5/5 | 1571 ± 51 | 254 ± 14 | 768 ± 256 | -2% | 2.0 ± 0.0 | 3.9 ± 1.1 | 3.4 ± 0.2 | -43% |
| deepseek/deepseek-v4-flash-0731 | A + B | 5/5 | 652 ± 35 | 169 ± 8 | 205 ± 280 | -56% | 1.0 ± 0.0 | 3.7 ± 1.4 | 3.0 ± 0.5 | -49% |
| google/gemini-3.5-flash-lite | Baseline | 5/5 | 672 ± 0 | 142 ± 9 | 0 ± 0 | +0% | 2.0 ± 0.0 | 5.8 ± 0.1 | 5.8 ± 0.1 | +0% |
| google/gemini-3.5-flash-lite | A: finish on verified | 5/5 | 285 ± 0 | 57 ± 0 | 0 ± 0 | -58% | 1.0 ± 0.0 | 4.9 ± 0.2 | 4.9 ± 0.1 | -16% |
| google/gemini-3.5-flash-lite | B: reuse plugin process | 5/5 | 672 ± 0 | 136 ± 7 | 0 ± 0 | -1% | 2.0 ± 0.0 | 3.9 ± 1.0 | 3.4 ± 0.2 | -40% |
| google/gemini-3.5-flash-lite | A + B | 5/5 | 285 ± 0 | 57 ± 0 | 0 ± 0 | -58% | 1.0 ± 0.0 | 3.6 ± 1.6 | 3.0 ± 0.3 | -49% |

## protocol-trace

| Model | Variant | Success | Input tokens | Output tokens | Cached tokens | Δ tokens | Model calls | Latency (s) | Warm latency (s) | Δ warm |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | Baseline | 2/5 | 2140 ± 1 | 406 ± 28 | 0 ± 0 | +0% | 2.0 ± 0.0 | 7.7 ± 0.5 | 7.6 ± 0.6 | +0% |
| anthropic/claude-haiku-5.5 | A: finish on verified | 5/5 | 921 ± 0 | 382 ± 55 | 0 ± 0 | -49% | 1.0 ± 0.0 | 6.6 ± 0.4 | 6.5 ± 0.4 | -15% |
| anthropic/claude-haiku-5.5 | B: reuse plugin process | 2/5 | 2140 ± 1 | 470 ± 46 | 0 ± 0 | +2% | 2.0 ± 0.0 | 5.2 ± 1.1 | 4.8 ± 0.4 | -37% |
| anthropic/claude-haiku-5.5 | A + B | 4/5 | 921 ± 0 | 378 ± 17 | 0 ± 0 | -49% | 1.0 ± 0.0 | 4.5 ± 1.3 | 3.9 ± 0.2 | -48% |
| deepseek/deepseek-v4-flash-0731 | Baseline | 5/5 | 1886 ± 29 | 349 ± 39 | 1024 ± 0 | +0% | 2.0 ± 0.0 | 6.2 ± 0.5 | 6.1 ± 0.4 | +0% |
| deepseek/deepseek-v4-flash-0731 | A: finish on verified | 5/5 | 722 ± 43 | 262 ± 31 | 410 ± 229 | -56% | 1.0 ± 0.0 | 5.5 ± 0.4 | 5.5 ± 0.4 | -10% |
| deepseek/deepseek-v4-flash-0731 | B: reuse plugin process | 5/5 | 1787 ± 108 | 302 ± 42 | 922 ± 229 | -7% | 2.0 ± 0.0 | 4.4 ± 2.0 | 3.5 ± 0.3 | -42% |
| deepseek/deepseek-v4-flash-0731 | A + B | 5/5 | 738 ± 35 | 308 ± 21 | 307 ± 280 | -53% | 1.0 ± 0.0 | 3.7 ± 1.3 | 3.1 ± 0.2 | -48% |
| google/gemini-3.5-flash-lite | Baseline | 5/5 | 660 ± 0 | 120 ± 3 | 0 ± 0 | +0% | 2.0 ± 0.0 | 5.9 ± 0.2 | 5.9 ± 0.2 | +0% |
| google/gemini-3.5-flash-lite | A: finish on verified | 5/5 | 295 ± 0 | 84 ± 0 | 0 ± 0 | -51% | 1.0 ± 0.0 | 4.8 ± 0.2 | 4.8 ± 0.1 | -19% |
| google/gemini-3.5-flash-lite | B: reuse plugin process | 5/5 | 660 ± 0 | 118 ± 3 | 0 ± 0 | -0% | 2.0 ± 0.0 | 3.9 ± 1.3 | 3.3 ± 0.3 | -43% |
| google/gemini-3.5-flash-lite | A + B | 5/5 | 295 ± 0 | 84 ± 0 | 0 ± 0 | -51% | 1.0 ± 0.0 | 3.3 ± 1.3 | 2.7 ± 0.1 | -54% |

## league

| Model | Variant | Success | Input tokens | Output tokens | Cached tokens | Δ tokens | Model calls | Latency (s) | Warm latency (s) | Δ warm |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | Baseline | 5/5 | 2341 ± 63 | 437 ± 30 | 0 ± 0 | +0% | 2.0 ± 0.0 | 7.3 ± 0.4 | 7.2 ± 0.4 | +0% |
| anthropic/claude-haiku-5.5 | A: finish on verified | 5/5 | 1243 ± 677 | 262 ± 108 | 0 ± 0 | -46% | 1.2 ± 0.4 | 6.3 ± 0.9 | 5.9 ± 0.3 | -18% |
| anthropic/claude-haiku-5.5 | B: reuse plugin process | 5/5 | 2313 ± 0 | 400 ± 24 | 0 ± 0 | -2% | 2.0 ± 0.0 | 4.7 ± 1.0 | 4.2 ± 0.2 | -41% |
| anthropic/claude-haiku-5.5 | A + B | 5/5 | 940 ± 0 | 212 ± 5 | 0 ± 0 | -59% | 1.0 ± 0.0 | 4.0 ± 1.2 | 3.5 ± 0.8 | -51% |
| deepseek/deepseek-v4-flash-0731 | Baseline | 5/5 | 1893 ± 86 | 331 ± 17 | 922 ± 428 | +0% | 2.0 ± 0.0 | 7.0 ± 0.6 | 6.9 ± 0.7 | +0% |
| deepseek/deepseek-v4-flash-0731 | A: finish on verified | 5/5 | 723 ± 43 | 264 ± 19 | 614 ± 140 | -56% | 1.0 ± 0.0 | 5.6 ± 0.4 | 5.4 ± 0.3 | -21% |
| deepseek/deepseek-v4-flash-0731 | B: reuse plugin process | 5/5 | 1995 ± 70 | 374 ± 45 | 1075 ± 334 | +7% | 2.0 ± 0.0 | 4.1 ± 0.9 | 3.8 ± 0.4 | -46% |
| deepseek/deepseek-v4-flash-0731 | A + B | 5/5 | 770 ± 0 | 277 ± 7 | 461 ± 421 | -53% | 1.0 ± 0.0 | 3.5 ± 1.3 | 2.9 ± 0.1 | -58% |
| google/gemini-3.5-flash-lite | Baseline | 5/5 | 792 ± 0 | 138 ± 3 | 0 ± 0 | +0% | 2.0 ± 0.0 | 6.0 ± 0.2 | 5.9 ± 0.2 | +0% |
| google/gemini-3.5-flash-lite | A: finish on verified | 5/5 | 328 ± 0 | 96 ± 0 | 0 ± 0 | -54% | 1.0 ± 0.0 | 5.0 ± 0.2 | 4.9 ± 0.1 | -18% |
| google/gemini-3.5-flash-lite | B: reuse plugin process | 5/5 | 792 ± 0 | 138 ± 11 | 0 ± 0 | -0% | 2.0 ± 0.0 | 4.0 ± 1.0 | 3.5 ± 0.1 | -41% |
| google/gemini-3.5-flash-lite | A + B | 5/5 | 328 ± 0 | 96 ± 0 | 0 ± 0 | -54% | 1.0 ± 0.0 | 3.1 ± 1.1 | 2.6 ± 0.1 | -56% |

## Failures

- baseline / anthropic/claude-haiku-5.5 / protocol-trace rep2: input_parsing: task arguments differ from the prompt in: trace
- baseline / anthropic/claude-haiku-5.5 / protocol-trace rep4: input_parsing: task arguments differ from the prompt in: trace
- baseline / anthropic/claude-haiku-5.5 / protocol-trace rep5: input_parsing: task arguments differ from the prompt in: trace
- baseline / google/gemini-3.5-flash-lite / balanced-batch rep5: verifier: partition is not the canonical optimum
- B_reuse / anthropic/claude-haiku-5.5 / protocol-trace rep1: input_parsing: task arguments differ from the prompt in: trace
- B_reuse / anthropic/claude-haiku-5.5 / protocol-trace rep2: input_parsing: task arguments differ from the prompt in: trace
- B_reuse / anthropic/claude-haiku-5.5 / protocol-trace rep4: input_parsing: task arguments differ from the prompt in: trace
- B_reuse / google/gemini-3.5-flash-lite / balanced-batch rep2: verifier: partition is not the canonical optimum
- AB / anthropic/claude-haiku-5.5 / protocol-trace rep1: input_parsing: task arguments differ from the prompt in: trace
- AB / google/gemini-3.5-flash-lite / balanced-batch rep1: verifier: partition is not the canonical optimum
- AB / google/gemini-3.5-flash-lite / balanced-batch rep2: verifier: partition is not the canonical optimum
