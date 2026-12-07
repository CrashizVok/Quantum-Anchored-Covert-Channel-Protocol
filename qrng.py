# Copyright (c) 2026 Regő Botond Ronyecz (CrashiZ)
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Licensed under the Polyform Noncommercial License 1.0.0. See LICENSE.
# SAFETY: This file simulates the Q# RandomBit operation in Python. It is not a real QRNG.
# QACCP is QRNG-anchored; without a real quantum source the scheme is not safe.

import secrets

QSHARP_SOURCE = """namespace QACCP.Random {
    open Microsoft.Quantum.Intrinsic;
    open Microsoft.Quantum.Measurement;

    operation RandomBit() : Result {
        use q = Qubit();
        H(q);
        let result = M(q);
        Reset(q);
        return result;
    }
}"""


def random_bytes(n):
    return secrets.token_bytes(n)


def random_bits(n):
    raw = secrets.token_bytes((n + 7) // 8)
    return "".join(f"{byte:08b}" for byte in raw)[:n]
