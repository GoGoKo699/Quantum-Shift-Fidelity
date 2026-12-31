# Why every optimizer has a backward shift

[Model and result](README.md) · [Learning map](../learning/README.md)

Assume divisibility and $`K\ge3`$. At equality every adjacent pair satisfies
$`\|L_{i}L_{i+1}\|_2=\sqrt q`$, where $`\|\cdot\|_2`$ denotes the Hilbert–Schmidt norm.
Otherwise group that pair as one factor and use the remaining nonempty product as the
other factor in the trace inequality. It follows that $`L_i^\dagger L_i`$ is the identity
on the image of $`L_{i+1}`$. This image has dimension at least $`q`$ by the norm
estimates. To see the identity, the positive operator $`I-L_i^\dagger L_i`$ has zero
quadratic form on each column of $`L_{i+1}`$ since the sum of those forms is the squared
norm loss. The trace of $`L_i^\dagger L_i`$ is exactly $`q`$, forcing a rank-$`q`$
projection and equality of the two spaces.

The cyclic product on this shared space is a unitary with trace of modulus $`q`$, so it
is scalar. Choose orthonormal vectors $`v_{i,c}`$, $`1\le c\le q`$, spanning the initial
space of each $`L_i`$, aligned so that $`L_{i}v_{i,c}=e^{i\theta_i}v_{i-1,c}`$. For every
unit vector in this initial space, the reshaped matrix times $`\sqrt B`$ is an isometry
by the equality criterion above. Thus the matrices
$`V_{i,c}=\sqrt B\,\mathrm{reshape}(v_{i,c})`$ satisfy
$`V_{i,c}^\dagger V_{i,e}=\delta_{ce}I_B`$ by polarization. Their concatenation $`V_i`$
identifies a $`q`$-level factor times a $`B`$-level factor with the entire block.

Undoing the entry rearrangement gives

```math
(T_i)_{a'b,ab'}=e^{i\theta_i}\sum_c
(V_{i-1,c})_{a'b'}\overline{(V_{i,c})_{ab}}.
```

Contract the side wires while keeping the top and bottom open, after applying the
translation correction. In block coordinates $`V_i`$, the label $`b_i`$ remains at its
original block and $`c_i`$ goes to block $`i-1`$. This proves the structural assertion.
Conversely this form has the required trace whenever realized by an allowed circuit.

---

Previous · [Moving boundaries and the trace bound](contraction.md)

Next · [Earlier work and sources](../references/README.md)
