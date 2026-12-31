# Moving boundaries and the trace bound

[Model and result](README.md) · [Learning map](../learning/README.md)

Take $`m=d+1`$ and first assume divisibility with $`K\ge2`$. Place boundaries at time
zero between consecutive blocks of $`m`$ sites. At every layer move every boundary one
site left. If the old boundary was just after site $`s`$, assign a gate on $`(s-1,s)`$ to
the left region, with one output entering the right. Assign a gate on $`(s,s+1)`$ to the
right, with one input supplied from the left. These cases are mutually exclusive. An idle
or one-site wire at $`s`$ crosses just once as well. Since $`m\ge2`$ for $`d>0`$, these
assignments are consistent for all boundaries. This is the moving cut of
[Quantum Shift Erasure Depth](https://github.com/GoGoKo699/Quantum-Shift-Erasure-Depth/blob/cdfce94615852e56f0720c8c8bbbd68b4ef25841/science/moving-cut.md)
applied on the full ring. For depth zero the cuts are vertical.

Each region is now a unitary $`T_i`$ with bottom input dimension $`A=q^m`$, top output
dimension $`A`$, and one side input and one side output of dimension $`B=q^d`$. Indeed
each side wire is a new independent port after cutting, and the region consists of a
directed acyclic composition of gates routing all its inputs to its outputs. The side
wires point right. In the trace with $`S^\dagger`$ the top of region $`i`$ connects to
the bottom of region $`i-1`$, because the cuts moved $`d`$ sites and the correction moves
one more. The contraction is therefore

```math
\mathrm{Tr}(S^\dagger U)=\mathrm{Tr}(R_1\cdots R_K),
\qquad
(R_i)_{(a',b'),(a,b)}=(T_i)_{a'b,ab'} .
```

Here $`a,a'`$ index the bottom and top ports, and $`b',b`$ the left and right ports. All
indices take their full values. The two different directions are essential.

## A norm bound for one region

For a vector $`x`$ on a paired index, write $`X`$ for the corresponding $`A\times B`$
matrix. The Hilbert–Schmidt norm of $`R_i`$ is $`\sqrt{AB}`$ since rearranging entries
preserves the sum of squares. Its operator norm is at most $`B`$. In fact, for unit
$`x,y`$, the scalar $`y^\dagger R_i x`$ is the Hilbert–Schmidt pairing of $`T_i`$ with
the matrix having entries $`Y_{a'b'}\overline{X_{ab}}`$. The latter is
$`Y\otimes X^\dagger`$ up to a column permutation. Its trace norm is
$`\|Y\|_1\|X\|_1\le B`$, since both matrices have Hilbert–Schmidt norm one and rank at
most $`B`$. Unitarity of $`T_i`$ gives the claim. Equality requires
$`X^\dagger X=Y^\dagger Y=I_B/B`$.

Set $`L_i=R_i/B`$. Each is a contraction of squared Hilbert–Schmidt norm $`A/B=q`$. Using
the Hilbert–Schmidt pairing on the first factor and the remaining product yields

```math
\left|\mathrm{Tr}(L_1\cdots L_K)\right|
\le\|L_1\|_2\,\|L_2\cdots L_K\|_2
\le\|L_1\|_2\,\|L_2\|_2=q.
```

The final estimate uses contractivity of every factor after the second. Restoring $`B^K`$
and dividing by $`A^K`$ proves the sharp normalized amplitude bound.

For a remainder, partition into $`K=\lfloor n/m\rfloor`$ blocks of widths $`m+r_i\ge m`$.
When $`K=1`$ the upper bound is trivial. Otherwise the top of each block still moves left
exactly $`m`$ places after correction. It connects $`m`$ wires to the preceding block and
$`r_i`$ to its own bottom. Contracting these internal wires sums $`q^{r_i}`$ square
submatrices of the unitary, each of operator norm at most one and Hilbert–Schmidt norm at
most $`\sqrt{AB}`$. The same estimates acquire at most a factor $`q^{r_i}`$ apiece, which
cancels against the normalization of the extra sites.

---

Previous · [Model and result](README.md)

Next · [Why every optimizer has a backward shift](equality.md)
