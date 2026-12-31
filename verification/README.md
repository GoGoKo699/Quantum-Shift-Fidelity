# Reproducing the checks

Compare the cyclic contraction with direct traces and exhaust small swap circuits.

## Run locally

From the project root in a Python 3.12 environment, install the
[tested dependencies](requirements.txt) and run [the program](check.py). The calculations
need no data files.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Comparison

One test computes the dense six-qubit trace directly and compares it with a product of
reshuffled local matrices for pair swaps and 19 seeded random unitary layers. Another
enumerates every nearest-neighbor swap schedule at three small ring sizes, using cycle
counts to evaluate the normalized trace.

## What to expect

The dense and reshuffled amplitudes agree within 10⁻¹². The best swap amplitudes at
(sites, depth) equal (6, 1) → 1/4, (9, 2) → 1/4 and (8, 3) → 1/2. Square these to get
fidelity. Exhaustive enumeration here covers swaps, while the proof treats arbitrary
unitary gates.

The [proof](../science/README.md) gives the full validity conditions.

[Project overview](../README.md) · [Learning map](../learning/README.md)
