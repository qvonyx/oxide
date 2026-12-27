# Shared-prefix and unique-prompt scenarios

- timestamp: 2026-12-26T08:42:53+0200
- max_tokens: 16, reasoning_effort: high, temperature: 0.0
- each row uses a fresh server; unique prompt runs cold, then one unmeasured prefix request, then the measured shared-prefix extension

| Engine | Target | Scenario | Prompt tok | TTFT (ms) | PP (tok/s) | TG (tok/s) | Cached | Peak Phys GiB | Valid |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| oxide | 525 | unique | 524 | 338.0 | 1558.0 | 164.9 | - | - | True |
| oxide | 525 | shared-prefix | 517 | 330.1 | 1573.1 | 208.7 | - | - | True |
| oxide | 2048 | unique | 1965 | 1167.9 | 1684.8 | 93.7 | - | - | True |
| oxide | 2048 | shared-prefix | 1955 | 1148.2 | 1705.1 | 138.0 | - | - | True |
| oxide | 30000 | unique | 29732 | 24977.0 | 1190.5 | 98.2 | - | - | True |
| oxide | 30000 | shared-prefix | 29716 | 26605.7 | 1117.0 | 112.4 | - | - | True |
| splash | 525 | unique | 531 | 346.0 | 1534.8 | 142.9 | 0 | - | True |
| splash | 525 | shared-prefix | 514 | 58.0 | 586.3 | 135.7 | 480 | - | True |
| splash | 2048 | unique | 1966 | 1097.0 | 1792.2 | 207.1 | 0 | - | True |
| splash | 2048 | shared-prefix | 1949 | 45.6 | 635.4 | 191.7 | 1920 | - | True |
| splash | 30000 | unique | 29732 | 17593.8 | 1689.9 | 130.7 | 0 | - | True |
| splash | 30000 | shared-prefix | 29717 | 88.3 | 600.1 | 167.4 | 29664 | - | True |

## Validation failures

- oxide-525-unique: oxide scenario run warmup: missing rss_bytes
- oxide-525-unique: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-525-prefix-warmup: oxide scenario run warmup: missing rss_bytes
- oxide-525-prefix-warmup: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-525-shared-prefix: oxide scenario run warmup: missing rss_bytes
- oxide-525-shared-prefix: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-2048-unique: oxide scenario run warmup: missing rss_bytes
- oxide-2048-unique: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-2048-prefix-warmup: oxide scenario run warmup: missing rss_bytes
- oxide-2048-prefix-warmup: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-2048-shared-prefix: oxide scenario run warmup: missing rss_bytes
- oxide-2048-shared-prefix: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-30000-unique: oxide scenario run warmup: missing rss_bytes
- oxide-30000-unique: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-30000-prefix-warmup: oxide scenario run warmup: missing rss_bytes
- oxide-30000-prefix-warmup: oxide scenario run warmup: missing physical_footprint_bytes
- oxide-30000-shared-prefix: oxide scenario run warmup: missing rss_bytes
- oxide-30000-shared-prefix: oxide scenario run warmup: missing physical_footprint_bytes
- splash-525-unique: splash scenario run warmup: missing rss_bytes
- splash-525-unique: splash scenario run warmup: missing physical_footprint_bytes
- splash-525-prefix-warmup: splash scenario run warmup: missing rss_bytes
- splash-525-prefix-warmup: splash scenario run warmup: missing physical_footprint_bytes
- splash-525-shared-prefix: splash scenario run warmup: missing rss_bytes
- splash-525-shared-prefix: splash scenario run warmup: missing physical_footprint_bytes
- splash-2048-unique: splash scenario run warmup: missing rss_bytes
- splash-2048-unique: splash scenario run warmup: missing physical_footprint_bytes
- splash-2048-prefix-warmup: splash scenario run warmup: missing rss_bytes
- splash-2048-prefix-warmup: splash scenario run warmup: missing physical_footprint_bytes
- splash-2048-shared-prefix: splash scenario run warmup: missing rss_bytes
- splash-2048-shared-prefix: splash scenario run warmup: missing physical_footprint_bytes
- splash-30000-unique: splash scenario run warmup: missing rss_bytes
- splash-30000-unique: splash scenario run warmup: missing physical_footprint_bytes
- splash-30000-prefix-warmup: splash scenario run warmup: missing rss_bytes
- splash-30000-prefix-warmup: splash scenario run warmup: missing physical_footprint_bytes
- splash-30000-shared-prefix: splash scenario run warmup: missing rss_bytes
- splash-30000-shared-prefix: splash scenario run warmup: missing physical_footprint_bytes
