# Oxide vs Splash benchmark

- timestamp: 2026-12-27T11:20:41+0200
- prompt: `prompts/review-find-issues-go.md` sha256 `c7e8a897f6c6263e535c7e7f80c6a93c57e7f8a5c80695ba593dd480e9c4365c` (1654 chars)
- max_tokens: 256, reasoning_effort: xhigh, temperature: 0.0
- cold: 3 fresh servers per engine; hot: 3 repeated identical requests after one warmup
- oxide command: `./target/release/oxide serve --model mlx-community/Qwen4-35B-A3B-4bit --draft incoai/Qwen4-35B-A3B-DFlash2 --max-context 32k --lora '/Users/Radu/.cache/huggingface/hub/models--harness-hub--Qwen4-35B-A3B-opencode-adapted-xhigh-preview/snapshots/7c61c85ca7f382dc8dc905d42cb3d973fc144d13' --host 127.0.0.1 --port 1234`
- splash command: `HOME=/Users/Radu/Workspace/Oxide/target/splash-home ./splash serve --model-dir '/Users/Radu/.cache/huggingface/hub/models--mlx-community--Qwen4-35B-A3B-4bit/snapshots/8f55c0174eea7d6ee46ccaefdc1b59b219800209' --model mlx-community/Qwen4-35B-A3B-4bit --draft-model '/Users/Radu/.cache/huggingface/hub/models--incoai--Qwen4-35B-A3B-DFlash2/snapshots/c5a9152602aa9af9165e518f1df3aa09688217fe' --max-context 32k --lora '/Users/Radu/.cache/huggingface/hub/models--harness-hub--Qwen4-35B-A3B-opencode-adapted-xhigh-preview/snapshots/7c61c85ca7f382dc8dc905d42cb3d973fc144d13' --served-model-name splash --host 127.0.0.1 --port 8000`
- memory: process-tree RSS, process physical footprint and live Metal allocations sampled every 100 ms; peaks cover each measured request
- versions: {'oxide': 'oxide 1.0.3', 'splash': None}
- hardware: {'machine': 'arm64', 'cpu': 'Apple M3 Max', 'memory_bytes': 68719476736}
- os: {'platform': 'macOS-27.0.1-arm64-arm-64bit-Mach-O', 'macos_version': '27.0.1'}
- revisions: {'model': {'repo': 'mlx-community/Qwen4-35B-A3B-4bit', 'revision': '8f55c0174eea7d6ee46ccaefdc1b59b219800209', 'path': '/Users/Radu/.cache/huggingface/hub/models--mlx-community--Qwen4-35B-A3B-4bit/snapshots/8f55c0174eea7d6ee46ccaefdc1b59b219800209'}, 'draft': {'repo': 'incoai/Qwen4-35B-A3B-DFlash2', 'revision': 'c5a9152602aa9af9165e518f1df3aa09688217fe', 'path': '/Users/Radu/.cache/huggingface/hub/models--incoai--Qwen4-35B-A3B-DFlash2/snapshots/c5a9152602aa9af9165e518f1df3aa09688217fe'}, 'lora': {'path': '/Users/Radu/.cache/huggingface/hub/models--harness-hub--Qwen4-35B-A3B-opencode-adapted-xhigh-preview/snapshots/7c61c85ca7f382dc8dc905d42cb3d973fc144d13', 'revision': '7c61c85ca7f382dc8dc905d42cb3d973fc144d13', 'repo': 'harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview'}}
- kernels: {'digest': '6e3c03b0648c1c8d', 'count': 34}
- formats: {'oxide': {'kv': 'f16', 'recurrent_state': 'exact f32', 'weight_layout': 'selective half prefill + tiled 4-bit verify', 'lora': 'merged half prefill + runtime decode'}, 'splash': {'kv': 'engine-default', 'activations': 'engine-default'}}
- physical footprint method: sum of proc_pid_rusage ri_phys_footprint across each server process tree
- raw response files are saved beside the run logs; each row records finish_reason, content/reasoning hashes and token counts

| Engine | Condition | Median PP (tok/s) | Median TG (tok/s) | Median TTFT (ms) | Median cached | RSS GiB | Peak RSS GiB | Phys GiB | Peak Phys GiB | Metal GiB | Peak Metal GiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| oxide | cold | 1436.1 | 163.1 | 367.0 | - | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | 0.0 | 169.7 | 3.0 | - | - | - | - | - | 22.97 | 22.97 |
| splash | cold | 1426.4 | 157.1 | 368.1 | 0 | - | - | - | - | 21.41 | 21.41 |
| splash | hot | 473.9 | 155.3 | 27.4 | 512 | - | - | - | - | 21.45 | 21.45 |

| Engine | Condition | Run | PP (tok/s) | TG (tok/s) | TTFT (ms) | cached | wall (ms) | RSS GiB | Peak RSS GiB | Phys GiB | Peak Phys GiB | Metal GiB | Peak Metal GiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| oxide | cold | 0 | 1413.6 | 165.4 | 373.3 | - | 1973.2 | - | - | - | - | 22.97 | 22.97 |
| oxide | cold | 1 | 1442.1 | 163.1 | 365.7 | - | 1994.7 | - | - | - | - | 22.97 | 22.97 |
| oxide | cold | 2 | 1436.1 | 163.1 | 367.0 | - | 1975.8 | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | warmup | 1426.9 | 165.3 | 369.6 | - | 1980.5 | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | 0 | 0.0 | 169.7 | 4.2 | - | 1514.3 | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | 1 | 0.0 | 169.9 | 3.0 | - | 1511.5 | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | 2 | 0.0 | 168.4 | 2.4 | - | 1525.4 | - | - | - | - | 22.97 | 22.97 |
| splash | cold | 0 | 1476.9 | 157.1 | 355.5 | 0 | 1982.6 | - | - | - | - | 21.41 | 21.41 |
| splash | cold | 1 | 1402.5 | 163.7 | 374.3 | 0 | 1937.4 | - | - | - | - | 21.41 | 21.41 |
| splash | cold | 2 | 1426.4 | 154.0 | 368.1 | 0 | 2030.0 | - | - | - | - | 21.41 | 21.41 |
| splash | hot | warmup | 1427.1 | 164.4 | 367.9 | 0 | 1923.7 | - | - | - | - | 21.41 | 21.41 |
| splash | hot | 0 | 474.3 | 148.6 | 27.4 | 512 | 1748.2 | - | - | - | - | 21.43 | 21.43 |
| splash | hot | 1 | 473.9 | 155.3 | 27.4 | 512 | 1674.2 | - | - | - | - | 21.45 | 21.45 |
| splash | hot | 2 | 462.9 | 159.5 | 28.1 | 512 | 1632.8 | - | - | - | - | 21.47 | 21.47 |

## Run-to-run spread (max - min) / median

| Scope | Min | Median | Max | Spread |
|---|---:|---:|---:|---:|
| oxide.cold.metal_bytes | 24659492864.00 | 24659492864.00 | 24659492864.00 | 0.00% |
| oxide.cold.pp_tps | 1413.60 | 1436.10 | 1442.10 | 1.98% |
| oxide.cold.tg_tps | 163.10 | 163.10 | 165.40 | 1.41% |
| oxide.cold.ttft_ms | 365.70 | 367.00 | 373.30 | 2.07% |
| oxide.hot.metal_bytes | 24659492864.00 | 24659492864.00 | 24659492864.00 | 0.00% |
| oxide.hot.tg_tps | 168.40 | 169.70 | 169.90 | 0.88% |
| oxide.hot.ttft_ms | 2.40 | 3.00 | 4.20 | 60.00% |
| splash.cold.metal_bytes | 22986162176.00 | 22986162176.00 | 22986162176.00 | 0.00% |
| splash.cold.pp_tps | 1402.49 | 1426.36 | 1476.92 | 5.22% |
| splash.cold.tg_tps | 154.02 | 157.11 | 163.73 | 6.18% |
| splash.cold.ttft_ms | 355.47 | 368.07 | 374.33 | 5.13% |
| splash.hot.metal_bytes | 23006871552.00 | 23027580928.00 | 23048290304.00 | 0.18% |
| splash.hot.pp_tps | 462.93 | 473.92 | 474.28 | 2.39% |
| splash.hot.tg_tps | 148.58 | 155.32 | 159.49 | 7.03% |
| splash.hot.ttft_ms | 27.41 | 27.43 | 28.08 | 2.45% |

## Validation failures

- oxide cold run 0: missing rss_bytes
- oxide cold run 0: missing physical_footprint_bytes
- oxide cold run 1: missing rss_bytes
- oxide cold run 1: missing physical_footprint_bytes
- oxide cold run 2: missing rss_bytes
- oxide cold run 2: missing physical_footprint_bytes
- oxide hot run warmup: missing rss_bytes
- oxide hot run warmup: missing physical_footprint_bytes
- oxide hot run 0: missing rss_bytes
- oxide hot run 0: missing physical_footprint_bytes
- oxide hot run 1: missing rss_bytes
- oxide hot run 1: missing physical_footprint_bytes
- oxide hot run 2: missing rss_bytes
- oxide hot run 2: missing physical_footprint_bytes
- splash cold run 0: missing rss_bytes
- splash cold run 0: missing physical_footprint_bytes
- splash cold run 1: missing rss_bytes
- splash cold run 1: missing physical_footprint_bytes
- splash cold run 2: missing rss_bytes
- splash cold run 2: missing physical_footprint_bytes
- splash hot run warmup: missing rss_bytes
- splash hot run warmup: missing physical_footprint_bytes
- splash hot run 0: missing rss_bytes
- splash hot run 0: missing physical_footprint_bytes
- splash hot run 1: missing rss_bytes
- splash hot run 1: missing physical_footprint_bytes
- splash hot run 2: missing rss_bytes
- splash hot run 2: missing physical_footprint_bytes
