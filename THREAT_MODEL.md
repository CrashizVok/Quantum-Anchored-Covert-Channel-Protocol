<!--
Copyright (c) 2026 Regő Botond Ronyecz (CrashiZ)
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Licensed under the Polyform Noncommercial License 1.0.0. See LICENSE.
-->

# Quantum-Anchored Covert Channel Protocol (QACCP) threat model

## Scope

This model covers the basic encode and decode in this repository. It does not cover a deployed system.

## Assets

- The message M.
- The carrier Q.
- The position set κ and the passphrase that derives it.

## Adversary

The warden sees S on the channel. The warden may know Q, may modify S, and may observe N, K, and timing. The warden does not know κ or the passphrase.

## Assumptions

- Q is secret, fresh, and uniform for every message.
- The passphrase is long and random. The code derives κ from it with SHA-256.
- The QRNG source is real and healthy. The QRNG is the basis of the scheme, not an optional feature. The `secrets` fallback in `qrng.py` is a simulation and is not safe.
- The endpoints are trusted.

## Threats

| ID | Threat | Severity | Effect |
| --- | --- | --- | --- |
| T1 | Q is public | High | S XOR Q exposes the 1 message bits; the 0 bits remain ambiguous without κ. |
| T2 | Q is reused | High | S1 XOR S2 leaves M1 XOR M2 at the reused positions. |
| T3 | Weak passphrase | High | The code derives κ from a passphrase, so the search space is the passphrase entropy, not C(N, K). |
| T4 | No authentication | Medium | A bit flip in S is undetected. |
| T5 | Traffic analysis | Medium | N, K, and r = N/K reveal the message length and activity. |
| T6 | Endpoint compromise | High | Q and the passphrase live in memory. |
| T7 | QRNG fallback or weak source | High | The `secrets` simulation removes the QRNG anchor; without a real QRNG the scheme is not safe. |

## What the code does not provide

- A security proof.
- Authentication of S.
- Protection when Q is public, reused, or weak.
- Protection against a compromised endpoint.

## Recommendation

Use a long passphrase. Keep Q secret and fresh. Treat this code as a prototype, not a secure channel.
