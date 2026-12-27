# Oxide vs Splash benchmark

- timestamp: 2026-12-26T14:30:24+0200
- prompt: `prompts/review-find-issues-go.md` sha256 `c7e8a897f6c6263e535c7e7f80c6a93c57e7f8a5c80695ba593dd480e9c4365c` (1654 chars)
- max_tokens: 256, reasoning_effort: xhigh, temperature: 0.0
- cold: 1 fresh servers per engine; hot: 2 repeated identical requests after one warmup
- oxide command: `./target/release/oxide serve --model mlx-community/Qwen4-35B-A3B-4bit --draft incoai/Qwen4-35B-A3B-DFlash2 --max-context 32k --lora '/Users/Radu/.cache/huggingface/hub/models--harness-hub--Qwen4-35B-A3B-opencode-adapted-xhigh-preview/snapshots/7c61c85ca7f382dc8dc905d42cb3d973fc144d13' --host 127.0.0.1 --port 1234`
- splash command: `HOME=/Users/Radu/Workspace/Oxide/target/splash-home ./splash serve --model-dir '/Users/Radu/.cache/huggingface/hub/models--mlx-community--Qwen4-35B-A3B-4bit/snapshots/8f55c0174eea7d6ee46ccaefdc1b59b219800209' --model mlx-community/Qwen4-35B-A3B-4bit --draft-model '/Users/Radu/.cache/huggingface/hub/models--incoai--Qwen4-35B-A3B-DFlash2/snapshots/c5a9152602aa9af9165e518f1df3aa09688217fe' --max-context 32k --lora '/Users/Radu/.cache/huggingface/hub/models--harness-hub--Qwen4-35B-A3B-opencode-adapted-xhigh-preview/snapshots/7c61c85ca7f382dc8dc905d42cb3d973fc144d13' --served-model-name splash --host 127.0.0.1 --port 8000`
- memory: process-tree RSS, process physical footprint and live Metal allocations sampled every 100 ms; peaks cover each measured request
- versions: {'oxide': 'oxide 1.0.3', 'splash': None}
- hardware: {'machine': 'arm64', 'cpu': 'Apple M3 Max', 'memory_bytes': 68719476736}
- os: {'platform': 'macOS-27.0.1-arm64-arm-64bit-Mach-O', 'macos_version': '27.0.1'}
- revisions: {'model': {'repo': 'mlx-community/Qwen4-35B-A3B-4bit', 'revision': '8f55c0174eea7d6ee46ccaefdc1b59b219800209', 'path': '/Users/Radu/.cache/huggingface/hub/models--mlx-community--Qwen4-35B-A3B-4bit/snapshots/8f55c0174eea7d6ee46ccaefdc1b59b219800209'}, 'draft': {'repo': 'incoai/Qwen4-35B-A3B-DFlash2', 'revision': 'c5a9152602aa9af9165e518f1df3aa09688217fe', 'path': '/Users/Radu/.cache/huggingface/hub/models--incoai--Qwen4-35B-A3B-DFlash2/snapshots/c5a9152602aa9af9165e518f1df3aa09688217fe'}, 'lora': {'path': '/Users/Radu/.cache/huggingface/hub/models--harness-hub--Qwen4-35B-A3B-opencode-adapted-xhigh-preview/snapshots/7c61c85ca7f382dc8dc905d42cb3d973fc144d13', 'revision': '7c61c85ca7f382dc8dc905d42cb3d973fc144d13', 'repo': 'harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview'}}
- kernels: {'digest': 'cbcb98063fea3119', 'count': 34}
- formats: {'oxide': {'kv': 'f16', 'recurrent_state': 'exact f32', 'weight_layout': 'selective half prefill + tiled 4-bit verify', 'lora': 'merged half prefill + runtime decode'}, 'splash': {'kv': 'engine-default', 'activations': 'engine-default'}}
- physical footprint method: sum of proc_pid_rusage ri_phys_footprint across each server process tree
- raw response files are saved beside the run logs; each row records finish_reason, content/reasoning hashes and token counts

| Engine | Condition | Median PP (tok/s) | Median TG (tok/s) | Median TTFT (ms) | Median cached | RSS GiB | Peak RSS GiB | Phys GiB | Peak Phys GiB | Metal GiB | Peak Metal GiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| oxide | cold | 1422.8 | 149.3 | 371.1 | - | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | 0.0 | 162.8 | 7.4 | - | - | - | - | - | 22.97 | 22.97 |
| splash | cold | 1447.8 | 169.8 | 362.6 | 0 | - | - | - | - | 21.41 | 21.41 |
| splash | hot | 474.2 | 161.5 | 27.4 | 512 | - | - | - | - | 21.44 | 21.44 |

| Engine | Condition | Run | PP (tok/s) | TG (tok/s) | TTFT (ms) | cached | wall (ms) | RSS GiB | Peak RSS GiB | Phys GiB | Peak Phys GiB | Metal GiB | Peak Metal GiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| oxide | cold | 0 | 1422.8 | 149.3 | 371.1 | - | 2152.3 | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | warmup | 1496.6 | 158.9 | 352.2 | - | 2023.8 | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | 0 | 0.0 | 164.3 | 7.8 | - | 1590.3 | - | - | - | - | 22.97 | 22.97 |
| oxide | hot | 1 | 0.0 | 161.3 | 7.1 | - | 1608.8 | - | - | - | - | 22.97 | 22.97 |
| splash | cold | 0 | 1447.8 | 169.8 | 362.6 | 0 | 1872.8 | - | - | - | - | 21.41 | 21.41 |
| splash | hot | warmup | 1429.8 | 162.0 | 367.2 | 0 | 1945.4 | - | - | - | - | 21.41 | 21.41 |
| splash | hot | 0 | 490.3 | 164.3 | 26.5 | 512 | 1583.5 | - | - | - | - | 21.43 | 21.43 |
| splash | hot | 1 | 458.1 | 158.7 | 28.4 | 512 | 1641.1 | - | - | - | - | 21.45 | 21.45 |

## Run-to-run spread (max - min) / median

| Scope | Min | Median | Max | Spread |
|---|---:|---:|---:|---:|
| oxide.hot.metal_bytes | 24659492864.00 | 24659492864.00 | 24659492864.00 | 0.00% |
| oxide.hot.tg_tps | 161.30 | 162.80 | 164.30 | 1.84% |
| oxide.hot.ttft_ms | 7.10 | 7.45 | 7.80 | 9.40% |
| splash.hot.metal_bytes | 23006871552.00 | 23017226240.00 | 23027580928.00 | 0.09% |
| splash.hot.pp_tps | 458.15 | 474.25 | 490.34 | 6.79% |
| splash.hot.tg_tps | 158.71 | 161.50 | 164.29 | 3.46% |
| splash.hot.ttft_ms | 26.51 | 27.44 | 28.38 | 6.79% |

## Validation failures

- oxide cold run 0: missing rss_bytes
- oxide cold run 0: missing physical_footprint_bytes
- oxide hot run warmup: missing rss_bytes
- oxide hot run warmup: missing physical_footprint_bytes
- oxide hot run 0: missing rss_bytes
- oxide hot run 0: missing physical_footprint_bytes
- oxide hot run 1: missing rss_bytes
- oxide hot run 1: missing physical_footprint_bytes
- splash cold run 0: missing rss_bytes
- splash cold run 0: missing physical_footprint_bytes
- splash hot run warmup: missing rss_bytes
- splash hot run warmup: missing physical_footprint_bytes
- splash hot run 0: missing rss_bytes
- splash hot run 0: missing physical_footprint_bytes
- splash hot run 1: missing rss_bytes
- splash hot run 1: missing physical_footprint_bytes
