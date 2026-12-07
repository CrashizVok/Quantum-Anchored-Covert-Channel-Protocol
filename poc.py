# Copyright (c) 2026 Regő Botond Ronyecz (CrashiZ)
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Licensed under the Polyform Noncommercial License 1.0.0. See LICENSE.


import hashlib

from qrng import random_bits

MESSAGE = "u_can_not_see_that"
KEY = "supersecretkey"
DUST = 4


def bits_from_text(text):
    return "".join(f"{byte:08b}" for byte in text.encode("utf-8"))


def text_from_bits(bits):
    raw = bytes(int(bits[index : index + 8], 2) for index in range(0, len(bits), 8))
    return raw.decode("utf-8", errors="replace").rstrip("\x00")


def derive_positions(key, n, k):
    seed = hashlib.sha256(key.encode("utf-8")).digest()
    positions = set()
    counter = 0
    while len(positions) < k:
        block = hashlib.sha256(seed + counter.to_bytes(8, "big")).digest()
        for offset in range(0, len(block) - 3, 4):
            positions.add(int.from_bytes(block[offset : offset + 4], "big") % n)
            if len(positions) == k:
                break
        counter += 1
    return sorted(positions)


def encode(message, key, dust):
    message_bits = bits_from_text(message)
    k = len(message_bits)
    if k == 0:
        raise ValueError("Message must not be empty.")
    if dust < 1:
        raise ValueError("Dust ratio must be at least 1.")
    n = k * dust
    q = random_bits(n)
    positions = derive_positions(key, n, k)
    s = list(q)
    for index, position in enumerate(positions):
        s[position] = "1" if s[position] != message_bits[index] else "0"
    return {"n": n, "k": k, "q": q, "s": "".join(s), "positions": positions}


def decode(payload, key):
    n = int(payload["n"])
    k = int(payload["k"])
    q = payload["q"]
    s = payload["s"]
    positions = derive_positions(key, n, k)
    bits = "".join("1" if s[position] != q[position] else "0" for position in positions)
    return text_from_bits(bits)


def grouped(bits):
    return " ".join(bits[index : index + 8] for index in range(0, len(bits), 8))


def main():
    payload = encode(MESSAGE, KEY, DUST)
    recovered = decode(payload, KEY)
    print("message:", MESSAGE)
    print("key:", KEY)
    print("dust:", DUST)
    print("n:", payload["n"])
    print("k:", payload["k"])
    print("q:", grouped(payload["q"]))
    print("s:", grouped(payload["s"]))
    print("positions:", payload["positions"])
    print("recovered:", recovered)


if __name__ == "__main__":
    main()
