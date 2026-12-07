<!--
Copyright (c) 2026 Regő Botond Ronyecz (CrashiZ)
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Licensed under the Polyform Noncommercial License 1.0.0. See LICENSE.
-->

# Quantum-Anchored Covert Channel Protocol (QACCP) specification

QACCP hides K message bits in N carrier bits. This document covers only the basic encode and decode. The implementation is `poc.py`.

## Notation

| Symbol | Meaning |
| --- | --- |
| N | carrier length in bits |
| K | message length in bits, K < N |
| M | message bits m1 ... mK |
| Q | carrier bits q1 ... qN |
| S | stego bits s1 ... sN |
| κ | K distinct positions in [0, N) |
| r | dust ratio N/K |

## Encoding

Input: M, Q, κ.
Output: S.

1. Copy Q to S.
2. For each j from 1 to K, let i = κ[j] and set s[i] = m[j] XOR q[i].

Every position outside κ keeps its Q bit.

## Decoding

Input: S, Q, κ.
Output: M.

1. For each j from 1 to K, let i = κ[j] and set m[j] = s[i] XOR q[i].
2. Read the K bits as the message.

## Worked example

N = 32, K = 8, r = 4. Positions are 0-based.

| Item | Value |
| --- | --- |
| Message | `o` |
| Message bits | `01101111` |
| Q | `10110010011011001110001001011101` |
| κ | `[1, 4, 6, 7, 10, 13, 19, 24]` |
| S | `10111000010010001111001011011101` |

The six positions where S differs from Q are 4, 6, 10, 13, 19, and 24.

## Parameters

- N and K are positive integers with K < N.
- κ contains K distinct positions in [0, N).
- r = N/K. The POC uses `DUST` as r and sets N = K * r.
- The QRNG source is the basis of the scheme, not an optional feature. The POC's `qrng.py` simulates the Q# `RandomBit` with `secrets`; it makes no external call and is not safe.
- The POC derives κ from a passphrase with SHA-256. The entropy of κ is the passphrase's entropy, not C(N, K). A short passphrase is the weak point.

## Correctness

For any M, Q, and κ that meet the constraints, decoding the encoded S with the same Q and κ returns M. `tests/run_tests.py` checks the worked example above.
