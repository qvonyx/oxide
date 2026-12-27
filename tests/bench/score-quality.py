#!/usr/bin/env python3
"""Validate reviewed code-review responses against the quality rubric.

The rubric lists the accepted unique findings and the false-positive claims.
Annotations under tests/bench/quality-review.json are human-reviewed labels keyed
by response hash. The scorer checks response integrity, finish reason, token
counts, rubric IDs and keyword evidence, then optionally enforces the parity gate
against the Splash baseline.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def canonical_sha256(body: dict) -> str:
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()


def response_text(body: dict) -> str:
    choices = body.get("choices") or []
    if not choices:
        return ""
    message = choices[0].get("message") or {}
    reasoning = message.get("reasoning_content") or message.get("reasoning") or ""
    content = message.get("content") or ""
    return f"{reasoning}\n{content}".lower()


def keyword_groups_match(text: str, groups: list[list[str]]) -> list[str]:
    missing = []
    for group in groups:
        if not any(term.lower() in text for term in group):
            missing.append("|".join(group))
    return missing


def resolve(path: str) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else ROOT / candidate


def load_json(path: Path) -> dict:
    return json.loads(path.read_text())


def review_entry(entry: dict, rubric: dict) -> tuple[dict, list[str]]:
    problems: list[str] = []
    valid_ids = {item["id"]: item for item in rubric["valid_findings"]}
    false_ids = {item["id"]: item for item in rubric["false_positive_claims"]}
    response_path = resolve(entry["response_file"])
    result = {
        "name": entry["name"],
        "engine": entry["engine"],
        "response_file": entry["response_file"],
        "finish_reason": entry.get("finish_reason"),
        "completion_tokens": entry.get("completion_tokens"),
        "prompt_tokens": entry.get("prompt_tokens"),
        "valid_findings": list(dict.fromkeys(entry.get("valid_findings", []))),
        "false_positives": list(dict.fromkeys(entry.get("false_positives", []))),
        "valid": True,
        "problems": problems,
    }
    if not response_path.exists():
        problems.append(f"response file missing: {response_path}")
        result["valid"] = False
        return result, problems
    body = load_json(response_path)
    digest = canonical_sha256(body)
    if digest != entry.get("response_sha256"):
        problems.append(
            f"response hash mismatch: got {digest}, expected {entry.get('response_sha256')}"
        )
    choices = body.get("choices") or []
    if not choices:
        problems.append("response has no choices")
        result["valid"] = False
        return result, problems
    first = choices[0]
    finish = first.get("finish_reason")
    usage = body.get("usage") or {}
    if finish != entry.get("finish_reason"):
        problems.append(
            f"finish_reason mismatch: got {finish}, reviewed {entry.get('finish_reason')}"
        )
    required_finish = rubric.get("gate", {}).get("require_finish_reason", "stop")
    if finish != required_finish:
        problems.append(
            f"quality run incomplete: finish_reason={finish}, required {required_finish}"
        )
    completion = usage.get("completion_tokens")
    prompt = usage.get("prompt_tokens")
    if completion != entry.get("completion_tokens"):
        problems.append(
            f"completion_tokens mismatch: got {completion}, reviewed {entry.get('completion_tokens')}"
        )
    if prompt != entry.get("prompt_tokens"):
        problems.append(
            f"prompt_tokens mismatch: got {prompt}, reviewed {entry.get('prompt_tokens')}"
        )
    if not isinstance(completion, int) or completion <= 0:
        problems.append("completion_tokens missing or zero")
    if not isinstance(prompt, int) or prompt <= 0:
        problems.append("prompt_tokens missing or zero")
    text = response_text(body)
    if not text.strip():
        problems.append("response text is empty")
    for finding in result["valid_findings"]:
        if finding not in valid_ids:
            problems.append(f"unknown valid finding id: {finding}")
            continue
        missing = keyword_groups_match(text, valid_ids[finding]["keywords"])
        if missing:
            problems.append(
                f"valid finding {finding} lacks keyword evidence: {missing}"
            )
    for finding in result["false_positives"]:
        if finding not in false_ids:
            problems.append(f"unknown false-positive id: {finding}")
    result["valid_findings_count"] = len(result["valid_findings"])
    result["false_positives_count"] = len(result["false_positives"])
    if problems:
        result["valid"] = False
    return result, problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rubric", default="tests/bench/quality-rubric.json")
    parser.add_argument("--annotations", default="tests/bench/quality-review.json")
    parser.add_argument("--gate", action="store_true", help="enforce parity against Splash")
    parser.add_argument("--json", action="store_true", help="print JSON summary")
    args = parser.parse_args()
    rubric = load_json(resolve(args.rubric))
    annotations = load_json(resolve(args.annotations))
    prompt_path = resolve(rubric["prompt_file"])
    prompt_sha = hashlib.sha256(prompt_path.read_bytes()).hexdigest()
    failures: list[str] = []
    if prompt_sha != rubric["prompt_sha256"]:
        failures.append(f"prompt sha256 mismatch: got {prompt_sha}")
    results = []
    for entry in annotations.get("reviewed", []):
        result, problems = review_entry(entry, rubric)
        results.append(result)
        failures.extend(f"{entry['name']}: {problem}" for problem in problems)
    by_engine = {}
    for result in results:
        by_engine.setdefault(result["engine"], []).append(result)
    if args.gate:
        oxide = [item for item in by_engine.get("oxide", []) if item["valid"]]
        splash = [item for item in by_engine.get("splash", []) if item["valid"]]
        if not oxide:
            failures.append("gate: no valid oxide quality review")
        if not splash:
            failures.append("gate: no valid splash quality review")
        if oxide and splash:
            oxide_entry = oxide[-1]
            splash_entry = splash[-1]
            margin = int(rubric.get("gate", {}).get("min_valid_findings_vs_splash", 0))
            if oxide_entry["valid_findings_count"] < splash_entry["valid_findings_count"] + margin:
                failures.append(
                    "gate: oxide valid findings "
                    f"{oxide_entry['valid_findings_count']} < splash "
                    f"{splash_entry['valid_findings_count']} + {margin}"
                )
            fp_margin = int(rubric.get("gate", {}).get("max_false_positive_regression", 0))
            if oxide_entry["false_positives_count"] > splash_entry["false_positives_count"] + fp_margin:
                failures.append(
                    "gate: oxide false positives "
                    f"{oxide_entry['false_positives_count']} > splash "
                    f"{splash_entry['false_positives_count']} + {fp_margin}"
                )
    if args.json:
        print(json.dumps({"results": results, "failures": failures}, indent=2))
    else:
        for result in results:
            state = "ok" if result["valid"] else "fail"
            print(
                f"{result['name']}: {state} valid={result.get('valid_findings_count', 0)} "
                f"false_positives={result.get('false_positives_count', 0)} "
                f"finish={result['finish_reason']} completion={result['completion_tokens']}"
            )
        for failure in failures:
            print(f"quality fail: {failure}")
    return 1 if failures and args.gate else 0


if __name__ == "__main__":
    sys.exit(main())
