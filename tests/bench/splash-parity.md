# Oxide vs Splash benchmark

- timestamp: 2026-12-27T11:27:56+0200
- prompt: `prompts/review-find-issues-go.md` sha256 `c7e8a897f6c6263e535c7e7f80c6a93c57e7f8a5c80695ba593dd480e9c4365c` (1654 chars)
- max_tokens: 256, reasoning_effort: xhigh, temperature: 0.0
- cold: 1 fresh servers per engine; hot: 1 repeated identical requests after one warmup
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
| oxide | cold | 1415.9 | 167.7 | 373.0 | - | 2.22 | 2.22 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | hot | 0.0 | 170.5 | 3.9 | - | 2.25 | 2.25 | 24.40 | 24.40 | 22.97 | 22.97 |
| splash | cold | 1468.3 | 159.3 | 357.6 | 0 | 2.85 | 2.85 | 22.74 | 22.74 | 21.41 | 21.41 |
| splash | hot | 472.8 | 146.4 | 27.5 | 512 | 2.86 | 2.86 | 22.78 | 22.78 | 21.43 | 21.43 |

| Engine | Condition | Run | PP (tok/s) | TG (tok/s) | TTFT (ms) | cached | wall (ms) | RSS GiB | Peak RSS GiB | Phys GiB | Peak Phys GiB | Metal GiB | Peak Metal GiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| oxide | cold | 0 | 1415.9 | 167.7 | 373.0 | - | 1953.2 | 2.22 | 2.22 | 24.40 | 24.40 | 22.97 | 22.97 |
| oxide | hot | warmup | 1432.3 | 166.2 | 368.7 | - | 2138.1 | 2.24 | 2.24 | 24.39 | 24.39 | 22.97 | 22.97 |
| oxide | hot | 0 | 0.0 | 170.5 | 3.9 | - | 1508.2 | 2.25 | 2.25 | 24.40 | 24.40 | 22.97 | 22.97 |
| splash | cold | 0 | 1468.3 | 159.3 | 357.6 | 0 | 1966.5 | 2.85 | 2.85 | 22.74 | 22.74 | 21.41 | 21.41 |
| splash | hot | warmup | 1442.1 | 163.0 | 364.1 | 0 | 1933.5 | 2.86 | 2.86 | 22.76 | 22.76 | 21.41 | 21.41 |
| splash | hot | 0 | 472.8 | 146.4 | 27.5 | 512 | 1774.9 | 2.86 | 2.86 | 22.78 | 22.78 | 21.43 | 21.43 |
