# Copyright (c) 2026 Regő Botond Ronyecz (CrashiZ)
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Licensed under the Polyform Noncommercial License 1.0.0. See LICENSE.

"""Run real encode/decode rounds with poc.py and print a result table."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from poc import bits_from_text, decode, derive_positions, encode

RUNS = [
    {"message": "o", "key": "alpha-7", "dust": 2},
    {"message": "hi", "key": "bravo-7", "dust": 3},
    {"message": "keys", "key": "charlie-7", "dust": 4},
    {"message": "tests", "key": "delta-7", "dust": 6},
    {"message": "u_found_me", "key": "echo-7", "dust": 8},
]
WRONG_KEY = "wrong-key"


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def run(config):
    payload = encode(config["message"], config["key"], config["dust"])
    decoded = decode(payload, config["key"])
    wrong_positions = derive_positions(WRONG_KEY, payload["n"], payload["k"])
    wrong_bits = "".join(
        "1" if payload["s"][i] != payload["q"][i] else "0" for i in wrong_positions
    )
    message_bits = bits_from_text(config["message"])
    wrong_match = sum(a == b for a, b in zip(wrong_bits, message_bits)) / len(
        message_bits
    )
    return {
        "config": config,
        "payload": payload,
        "decoded": decoded,
        "wrong_match": wrong_match,
        "changed": hamming(payload["q"], payload["s"]),
        "ones": payload["s"].count("1") / payload["n"],
        "ok": decoded == config["message"],
    }


def table(results):
    print(
        "| Round | Message | K | N | Dust | Bits changed | 1s in S | Decoded | Wrong key: bits correct |"
    )
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for i, r in enumerate(results, 1):
        p, c = r["payload"], r["config"]
        print(
            f"| {i} | `{c['message']}` | {p['k']} | {p['n']} | {c['dust']} | {r['changed']} "
            f"| {r['ones']:.0%} | `{r['decoded']}` {'✓' if r['ok'] else '✗'} | {r['wrong_match']:.0%} |"
        )


def main():
    results = [run(c) for c in RUNS]
    table(results)
    if not all(r["ok"] for r in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
