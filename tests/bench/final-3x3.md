# Oxide vs Splash benchmark

- timestamp: 2026-12-27T16:54:14+0200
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
| oxide | cold | 1503.6 | 179.6 | 350.8 | - | 2.23 | 2.23 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | hot | 0.0 | 184.6 | 3.0 | - | 2.25 | 2.25 | 24.40 | 24.40 | 22.97 | 22.97 |
| splash | cold | 1431.1 | 163.8 | 366.8 | 0 | 2.84 | 2.84 | 22.74 | 22.74 | 21.41 | 21.41 |
| splash | hot | 469.7 | 159.7 | 27.7 | 512 | 2.87 | 2.87 | 22.80 | 22.80 | 21.45 | 21.45 |

| Engine | Condition | Run | PP (tok/s) | TG (tok/s) | TTFT (ms) | cached | wall (ms) | RSS GiB | Peak RSS GiB | Phys GiB | Peak Phys GiB | Metal GiB | Peak Metal GiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| oxide | cold | 0 | 1503.4 | 175.5 | 350.9 | - | 1966.7 | 2.21 | 2.21 | 24.39 | 24.39 | 22.97 | 22.97 |
| oxide | cold | 1 | 1510.9 | 179.6 | 349.2 | - | 1817.1 | 2.25 | 2.25 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | cold | 2 | 1503.6 | 180.8 | 350.8 | - | 1818.1 | 2.23 | 2.23 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | hot | warmup | 1507.4 | 180.5 | 349.7 | - | 1827.0 | 2.24 | 2.24 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | hot | 0 | 0.0 | 184.6 | 3.7 | - | 1392.9 | 2.25 | 2.25 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | hot | 1 | 0.0 | 185.0 | 3.0 | - | 1389.2 | 2.25 | 2.25 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | hot | 2 | 0.0 | 183.5 | 3.0 | - | 1400.1 | 2.25 | 2.25 | 24.40 | 24.40 | 22.97 | 22.97 |
| splash | cold | 0 | 1431.1 | 164.6 | 366.8 | 0 | 1921.8 | 2.86 | 2.86 | 22.77 | 22.77 | 21.41 | 21.41 |
| splash | cold | 1 | 1437.4 | 163.8 | 365.2 | 0 | 1926.1 | 2.84 | 2.84 | 22.74 | 22.74 | 21.41 | 21.41 |
| splash | cold | 2 | 1415.8 | 160.7 | 370.8 | 0 | 1961.6 | 2.83 | 2.83 | 22.73 | 22.73 | 21.41 | 21.41 |
| splash | hot | warmup | 1435.1 | 167.5 | 365.8 | 0 | 1892.4 | 2.86 | 2.86 | 22.76 | 22.76 | 21.41 | 21.41 |
| splash | hot | 0 | 460.4 | 148.1 | 28.2 | 512 | 1754.1 | 2.86 | 2.86 | 22.78 | 22.78 | 21.43 | 21.43 |
| splash | hot | 1 | 469.7 | 160.9 | 27.7 | 512 | 1619.6 | 2.87 | 2.87 | 22.80 | 22.80 | 21.45 | 21.45 |
| splash | hot | 2 | 470.0 | 159.7 | 27.7 | 512 | 1628.7 | 2.87 | 2.87 | 22.82 | 22.82 | 21.47 | 21.47 |

## Run-to-run spread (max - min) / median

| Scope | Min | Median | Max | Spread |
|---|---:|---:|---:|---:|
| oxide.cold.metal_bytes | 24659492864.00 | 24659492864.00 | 24659492864.00 | 0.00% |
| oxide.cold.physical_footprint_bytes | 26183202256.00 | 26199717280.00 | 26200421864.00 | 0.07% |
| oxide.cold.pp_tps | 1503.40 | 1503.60 | 1510.90 | 0.50% |
| oxide.cold.rss_bytes | 2376024064.00 | 2391130112.00 | 2418327552.00 | 1.77% |
| oxide.cold.tg_tps | 175.50 | 179.60 | 180.80 | 2.95% |
| oxide.cold.ttft_ms | 349.20 | 350.80 | 350.90 | 0.48% |
| oxide.hot.metal_bytes | 24659492864.00 | 24659492864.00 | 24659492864.00 | 0.00% |
| oxide.hot.physical_footprint_bytes | 26202649944.00 | 26202715480.00 | 26203010416.00 | 0.00% |
| oxide.hot.rss_bytes | 2411544576.00 | 2411610112.00 | 2411790336.00 | 0.01% |
| oxide.hot.tg_tps | 183.50 | 184.60 | 185.00 | 0.81% |
| oxide.hot.ttft_ms | 3.00 | 3.00 | 3.70 | 23.33% |
| splash.cold.metal_bytes | 22986162176.00 | 22986162176.00 | 22986162176.00 | 0.00% |
| splash.cold.physical_footprint_bytes | 24409285344.00 | 24419951328.00 | 24443855608.00 | 0.14% |
| splash.cold.pp_tps | 1415.83 | 1431.11 | 1437.45 | 1.51% |
| splash.cold.rss_bytes | 3037626368.00 | 3048554496.00 | 3073900544.00 | 1.19% |
| splash.cold.tg_tps | 160.67 | 163.76 | 164.62 | 2.41% |
| splash.cold.ttft_ms | 365.23 | 366.85 | 370.81 | 1.52% |
| splash.hot.metal_bytes | 23006871552.00 | 23027580928.00 | 23048290304.00 | 0.18% |
| splash.hot.physical_footprint_bytes | 24460731152.00 | 24481620752.00 | 24502346512.00 | 0.17% |
| splash.hot.pp_tps | 460.37 | 469.69 | 470.03 | 2.06% |
| splash.hot.rss_bytes | 3075866624.00 | 3080732672.00 | 3085565952.00 | 0.31% |
| splash.hot.tg_tps | 148.10 | 159.71 | 160.89 | 8.00% |
| splash.hot.ttft_ms | 27.66 | 27.68 | 28.24 | 2.10% |
