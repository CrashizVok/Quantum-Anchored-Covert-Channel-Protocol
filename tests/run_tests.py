# Copyright (c) 2026 Regő Botond Ronyecz (CrashiZ)
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Licensed under the Polyform Noncommercial License 1.0.0. See LICENSE.

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from poc import bits_from_text, text_from_bits

Q = "10110010011011001110001001011101"
S = "10111000010010001111001011011101"
POSITIONS = [1, 4, 6, 7, 10, 13, 19, 24]
MESSAGE = "o"


def encode_vector(message, carrier, positions):
    bits = bits_from_text(message)
    result = list(carrier)
    for index, position in enumerate(positions):
        result[position] = "1" if result[position] != bits[index] else "0"
    return "".join(result)


def decode_vector(stego, carrier, positions):
    bits = "".join("1" if stego[position] != carrier[position] else "0" for position in positions)
    return text_from_bits(bits)


def main():
    assert encode_vector(MESSAGE, Q, POSITIONS) == S
    assert decode_vector(S, Q, POSITIONS) == MESSAGE
    print("SPEC vector: OK")
    print("N =", len(Q), "K =", len(POSITIONS), "r =", len(Q) // len(POSITIONS))


if __name__ == "__main__":
    main()
