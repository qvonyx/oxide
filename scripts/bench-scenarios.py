#!/usr/bin/env python3
"""Measure unique-prompt and shared-prefix/different-suffix latency.

Each engine gets a fresh server per target length. The server first serves one
unique prompt, then an unmeasured shared prefix, then a measured extension that
keeps the prefix and changes the suffix. Prompt token counts come back from the
engine so the report shows the real lengths.
"""

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_bench():
    path = ROOT / "scripts" / "bench-compare.py"
    spec = importlib.util.spec_from_file_location("bench_compare", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


WORDS = (
    "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu "
    "nu xi omicron pi rho sigma tau upsilon phi chi psi omega river stone "
    "forest cloud meadow harbor bridge lantern window garden signal matrix "
    "vector kernel memory cache stream token model route layer state value"
).split()


def make_prompt(seed: int, target_tokens: int) -> str:
    target_chars = max(64, int(target_tokens * 3.65))
    parts = [f"Report {seed}."]
    size = len(parts[0])
    index = 0
    while size < target_chars:
        chunk = (
            f"Record {seed}-{index}: "
            + " ".join(
                WORDS[(index * 7 + word * 11 + seed) % len(WORDS)]
                for word in range(18)
            )
            + "."
        )
        parts.append(chunk)
        size += len(chunk) + 1
        index += 1
    return "\n".join(parts)


def suffix_text(seed: int) -> str:
    return (
        f"\nFinal answer request {seed}: return the single word done and nothing else."
    )


def request(module, engine, port, prompt, max_tokens, timeout, monitor, path):
    payload = {
        "model": engine,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": 0.0,
        "stream": False,
        "reasoning_effort": "high",
    }
    return module.measure_request(engine, port, payload, timeout, monitor, path)


def main() -> int:
    bc = load_bench()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engines", default="oxide,splash")
    parser.add_argument("--lengths", default="525,2048,30000")
    parser.add_argument("--max-tokens", type=int, default=16)
    parser.add_argument("--oxide-port", type=int, default=1240)
    parser.add_argument("--splash-port", type=int, default=8010)
    parser.add_argument("--oxide-cmd", default=None)
    parser.add_argument("--splash-cmd", default=None)
    parser.add_argument("--lora-dir", default=None)
    parser.add_argument("--no-lora", action="store_true")
    parser.add_argument("--out", default="target/bench-compare/scenarios")
    parser.add_argument("--log-dir", default="target/bench-compare/scenarios-logs")
    parser.add_argument("--startup-timeout", type=float, default=300.0)
    parser.add_argument("--request-timeout", type=float, default=900.0)
    parser.add_argument("--memory-sample-ms", type=int, default=100)
    args = parser.parse_args()
    lora = None if args.no_lora else (args.lora_dir or bc.lora_dir())
    commands = {
        "oxide": args.oxide_cmd or bc.default_oxide_cmd(lora),
        "splash": args.splash_cmd or bc.default_splash_cmd(lora),
    }
    ports = {"oxide": args.oxide_port, "splash": args.splash_port}
    engines = [name.strip() for name in args.engines.split(",") if name.strip()]
    lengths = [int(value) for value in args.lengths.split(",") if value.strip()]
    log_dir = ROOT / args.log_dir
    log_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for engine in engines:
        for target in lengths:
            cmd = commands[engine].replace("{port}", str(ports[engine]))
            prefix = make_prompt(1000 + target + (1 if engine == "oxide" else 2), target - 32)
            unique = make_prompt(2000 + target + (1 if engine == "oxide" else 2), target)
            extended = prefix + suffix_text(target)
            proc, log, _, monitor = bc.start_server(
                engine,
                cmd,
                ports[engine],
                f"{engine}-{target}",
                log_dir,
                args.startup_timeout,
                args.memory_sample_ms,
            )
            try:
                for scenario, text, measured in (
                    ("unique", unique, True),
                    ("prefix-warmup", prefix, False),
                    ("shared-prefix", extended, True),
                ):
                    suffix = f"{engine}-{target}-{scenario}-response.json"
                    row = request(
                        bc,
                        engine,
                        ports[engine],
                        text,
                        args.max_tokens,
                        args.request_timeout,
                        monitor,
                        log_dir / suffix,
                    )
                    row.update(
                        {
                            "engine": engine,
                            "target_tokens": target,
                            "scenario": scenario,
                            "measured": measured,
                            "valid": row.get("valid", False),
                        }
                    )
                    rows.append(row)
                    if measured:
                        print(
                            f"{engine:6} target={target:6} {scenario:13} "
                            f"prompt={row.get('prompt_tokens')} "
                            f"ttft={row.get('ttft_ms')} pp={row.get('pp_tps')} "
                            f"tg={row.get('tg_tps')} cached={row.get('cached_tokens')} "
                            f"valid={row.get('valid')}"
                        )
            finally:
                monitor.close()
                bc.stop_server(proc)
                log.close()
    meta = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "engines": engines,
        "lengths": lengths,
        "max_tokens": args.max_tokens,
        "reasoning": "high",
        "temperature": 0.0,
        "oxide_cmd": commands["oxide"].replace("{port}", str(ports["oxide"])),
        "splash_cmd": commands["splash"].replace("{port}", str(ports["splash"])),
        "validation": [
            f"{row['engine']}-{row['target_tokens']}-{row['scenario']}: {problem}"
            for row in rows
            for problem in bc.validate_results(
                {row["engine"]: {"scenario": [row]}}, False
            )
        ],
    }
    out = Path(args.out)
    if not out.is_absolute():
        out = ROOT / out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".json").write_text(
        json.dumps({"meta": meta, "rows": rows}, indent=2) + "\n"
    )
    lines = [
        "# Shared-prefix and unique-prompt scenarios",
        "",
        f"- timestamp: {meta['timestamp']}",
        f"- max_tokens: {meta['max_tokens']}, reasoning_effort: {meta['reasoning']}, temperature: 0.0",
        "- each row uses a fresh server; unique prompt runs cold, then one unmeasured prefix request, then the measured shared-prefix extension",
        "",
        "| Engine | Target | Scenario | Prompt tok | TTFT (ms) | PP (tok/s) | TG (tok/s) | Cached | Peak Phys GiB | Valid |",
        "|---|---:|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for row in rows:
        if not row["measured"]:
            continue
        lines.append(
            f"| {row['engine']} | {row['target_tokens']} | {row['scenario']} | "
            f"{row.get('prompt_tokens')} | {bc.fmt(row.get('ttft_ms'))} | "
            f"{bc.fmt(row.get('pp_tps'))} | {bc.fmt(row.get('tg_tps'))} | "
            f"{bc.fmt(row.get('cached_tokens'), 0)} | "
            f"{bc.fmt_gib(row.get('request_peak_physical_footprint_bytes'))} | "
            f"{row.get('valid')} |"
        )
    if meta["validation"]:
        lines += ["", "## Validation failures", ""]
        lines.extend(f"- {item}" for item in meta["validation"])
    out.with_suffix(".md").write_text("\n".join(lines) + "\n")
    print(f"wrote {out.with_suffix('.json')} and {out.with_suffix('.md')}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
