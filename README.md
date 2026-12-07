<!--
Copyright (c) 2026 Regő Botond Ronyecz (CrashiZ)
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Licensed under the Polyform Noncommercial License 1.0.0. See LICENSE.
-->

<div align="center">

<img src="assets/banner.png" alt="QACCP: Quantum-Anchored Covert Channel Protocol" width="100%">

<br>

**A tiny steganographic protocol: hide K message bits inside N random bits.**
Reference implementation in plain Python. No dependencies.

<br>

[![tests](https://github.com/CrashizVok/Quantum-Anchored-Covert-Channel-Protocol/actions/workflows/tests.yml/badge.svg)](https://github.com/CrashizVok/Quantum-Anchored-Covert-Channel-Protocol/actions/workflows/tests.yml)

[![license](https://img.shields.io/badge/license-PolyForm%20Noncommercial%201.0.0-ffd426?style=flat-square)](LICENSE)
![python](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square)
![dependencies](https://img.shields.io/badge/dependencies-none-7ee787?style=flat-square)
![status](https://img.shields.io/badge/status-research%20prototype-orange?style=flat-square)

[**Specification**](SPEC.md) · [**Threat model**](THREAT_MODEL.md) · [**Example runs**](#example-runs) · [**Quick start**](#quick-start)

</div>

<br>

> [!WARNING]
> QACCP v0.1 is a research and teaching prototype. It has no authentication, no key exchange and no security proof. Do not use it as a secure channel.

<table>
<tr>
<td width="33%" valign="top"><b>Hides</b><br>K message bits among N random bits. Only a 1 bit changes the carrier, so S stays close to Q.</td>
<td width="33%" valign="top"><b>Needs</b><br>The random carrier Q and a passphrase that selects the K positions. Without both, the message is not recoverable.</td>
<td width="33%" valign="top"><b>Costs</b><br>N = K × dust ratio r. In the example runs r is between 2 and 8 carrier bits per message bit.</td>
</tr>
</table>

## How it works

<p align="center"><img src="assets/how-it-works.png" alt="Message, carrier and positions go into an XOR; the receiver reverses it with Q and the positions" width="100%"></p>

Q is N random bits. The passphrase derives K distinct positions κ. S copies Q, except at each chosen position, where S stores the message bit XOR the Q bit. The receiver needs Q and κ to reverse it. The full description is in [SPEC.md](SPEC.md).

<p align="center"><img src="assets/worked-example.png" alt="Worked example with N = 32 and K = 8" width="100%"></p>

## Example runs

Output of `python3 tests/demo_runs.py`: five real encode/decode rounds. Q is random, so your numbers will differ.

| Round | Message      | K   | N   | Dust | Bits changed | 1s in S | Decoded        | Wrong key: bits correct |
| ----- | ------------ | --- | --- | ---- | ------------ | ------- | -------------- | ----------------------- |
| 1     | `o`          | 8   | 16  | 2    | 6            | 50%     | `o` ✓          | 38%                     |
| 2     | `hi`         | 16  | 48  | 3    | 7            | 50%     | `hi` ✓         | 56%                     |
| 3     | `keys`       | 32  | 128 | 4    | 19           | 48%     | `keys` ✓       | 44%                     |
| 4     | `tests`      | 40  | 240 | 6    | 22           | 51%     | `tests` ✓      | 48%                     |
| 5     | `u_found_me` | 80  | 640 | 8    | 49           | 51%     | `u_found_me` ✓ | 41%                     |

- **Bits changed** is how many bits of S differ from Q. It equals the number of 1 bits in the message.
- **1s in S** is the share of 1 bits in the stego stream. It stays close to 50%, like a random stream (small N varies more).
- **Wrong key: bits correct** is how much of the message a wrong passphrase recovers: about 50%, which is guessing.

<p align="center"><img src="assets/qaccp_runs.png" alt="Q, S and S XOR Q for the last run" width="100%"></p>

Left: the random carrier Q. Middle: the stego stream S with the message inside. Right: the bits that differ. The first two look the same. Only someone who holds Q can compute the third panel.

## Does S look random?

2000 runs with random messages and random passphrases. The figure is `assets/statistics.png`.

<p align="center"><img src="assets/statistics.png" alt="Histograms: share of 1 bits in Q and S, and message bits recovered with a wrong passphrase" width="100%"></p>

On the left, S has the same share of 1 bits as Q and follows the ideal random curve. On the right, a wrong passphrase recovers about half of the message bits, which is chance. The right passphrase recovers all of them. This only measures the 1-bit share of S on its own. It is not a steganalysis result, and it assumes Q is uniform and secret.

## How strong is the key?

<p align="center"><img src="assets/key-strength.png" alt="Passphrase entropy compared with the number of position sets" width="100%"></p>

The number of possible position sets C(N, K) is huge, but an attacker does not search it. They guess the passphrase, because the POC derives κ from the passphrase with one plain SHA-256. SHA-256 is fast and not stretched, so short passphrases fall quickly. Use a long random passphrase, and in any real design a slow key derivation function.

## Quick start

```sh
python3 poc.py
python3 tests/run_tests.py
python3 tests/demo_runs.py
```

Edit `MESSAGE`, `KEY` and `DUST` at the top of `poc.py`. `DUST` is the dust ratio `r = N/K`. QACCP is QRNG-anchored: Q is the basis of the scheme, not an optional feature. The POC's `qrng.py` simulates the Q# `RandomBit` with `secrets`; it makes no external call and is not a real QRNG. It is not safe for production. The test checks the `SPEC.md` vector and prints `SPEC vector: OK`.

## Limits

Q must be secret and fresh. Reusing Q or publishing Q breaks the hiding. The code does not authenticate S and does not provide a security proof. More in [THREAT_MODEL.md](THREAT_MODEL.md).

## Files

| File                          | Purpose                                                    |
| ----------------------------- | ---------------------------------------------------------- |
| `SPEC.md`                     | notation, encode/decode, worked example                    |
| `THREAT_MODEL.md`             | threats and limits                                         |
| `poc.py`                      | basic encode/decode                                        |
| `tests/run_tests.py`          | deterministic SPEC vector test                             |
| `tests/demo_runs.py`          | five real runs and result table |
| `assets/`                     | banner and figures                                         |
| `.github/workflows/tests.yml` | runs the tests on every push                               |
| `CITATION.cff`                | citation metadata                                          |
| `LICENSE`                     | PolyForm Noncommercial 1.0.0                               |

## License

PolyForm Noncommercial 1.0.0. Commercial use needs a separate license. See `LICENSE`.

## Author

Regő Botond Ronyecz (CrashiZ), https://github.com/CrashizVok
