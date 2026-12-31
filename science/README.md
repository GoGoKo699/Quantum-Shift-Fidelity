# Exact fidelity of a shallow quantum shift

Each site of a ring contains a $`q`$-level system, $`q\ge2`$. Let $`S`$ shift every state
one site to the right. A depth-$`d`$ circuit $`U`$ uses disjoint arbitrary two-site gates
between neighbors at each layer, with arbitrary one-site gates and no auxiliary wires.
The figure of merit is the entanglement fidelity on a maximally mixed input,

```math
F(U,S)=|\mathrm{Tr}(S^\dagger U)/q^n|^2.
```

It is the success probability of testing the translated halves of $`n`$ maximally
entangled pairs jointly.

If $`n=K(d+1)`$ then the largest fidelity is exactly $`q^{-2(K-1)}`$. For $`K\ge3`$ every
maximizing circuit has a specific form. In some basis on each consecutive block of
$`d+1`$ sites, $`S^\dagger U`$ acts, up to a global phase, by shifting a single
$`q`$-level factor per block to the previous block and leaving every other factor fixed.
The basis changes are mathematical coordinates, with no assertion that arbitrary choices
can all be synthesized at that depth.

For $`n\ge d+1`$ without divisibility, replacing $`K`$ by the ceiling of $`n/(d+1)`$
gives a lower bound and replacing it by the floor gives an upper bound. In particular the
leading decay exponent for $`d+1=o(n)`$ is determined. The upper bound also applies to
classical randomizations by linearity of the fidelity with the pure target Choi state.

## An attainable overlap

Partition the ring into blocks of length at most $`d+1`$. A reverse sweep of adjacent
swaps rotates each block one step right. After correcting by $`S^\dagger`$, just the last
sites of the blocks undergo a cyclic permutation. A basis vector contributes to the trace
precisely when those sites agree, giving normalized amplitude $`q^{1-K}`$ for $`K`$
blocks. A global shift is exact with a single block.

## A worked example

Take six qubits and a single layer of pair swaps on (1,2), (3,4) and (5,6). Undo the
target translation. The odd sites are in place while the three even sites are permuted in
a cycle. A computational string contributes to the trace just when all three even bits
agree. This holds for one quarter of the strings, giving amplitude 1/4 and fidelity 1/16.

## Proof route

- [Moving boundaries and the trace bound](contraction.md)
- [Why every optimizer has a backward shift](equality.md)

See [how to reproduce the example checks](../verification/README.md), the
[learning map](../learning/README.md) and [related work](../references/README.md).

[Project overview](../README.md)
