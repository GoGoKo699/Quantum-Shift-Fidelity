# Learning map

How closely can a shallow circuit translate a completely full ring?

The first 11 questions connect local gates, translated Bell pairs and matrix norms. The
next 19 build a simultaneous cut of the whole ring, prove the overlap formula and
characterize equality.

## Guided reading

Terry Farrelly,
[A review of Quantum Cellular Automata](https://arxiv.org/pdf/1904.13318v2#page=6)
(2020), Sections 1.1, 5.2.1 and 5.5–5.6.

Section 1.1 illustrates the right shift and explains why an observed operator is pulled
back to the preceding site. Section 5.2.1 gives its one-dimensional index, and Sections
5.5–5.6 connect local maps with tensor networks. Here d counts circuit layers, while q
denotes the physical dimension. The calculation contracts the whole finite ring and
retains the number of consistent cyclic labels.

[Read the model and example](../science/README.md) ·
[Find the sources](../references/README.md)

## Background

### M01 · What is a one-site shift?

Follow an individual state forward and a measured observable backward around the ring.

Start here · [Model and result](../science/README.md)

### M02 · What does a finite-depth circuit allow?

Separate disjoint neighboring gates in one layer from updates using a second rail.

Builds on M01 · [Model and result](../science/README.md)

### M03 · Why do swaps have to move another state back?

Trace both unknown inputs of a reversible two-site exchange.

Builds on M02 · [Model and result](../science/README.md)

### M04 · How can a block be rotated?

Sweep adjacent swaps from the right end to put each interior input into its target
position.

Builds on M01, M03 · [Model and result](../science/README.md)

### M05 · Which state tests the entire translation?

Pair each site with an inert reference and apply the simulator to one half of each pair.

Builds on M01 · [Model and result](../science/README.md)

### M06 · Where does the trace appear?

Expand the overlap of the two purified outputs in the computational basis.

Builds on M05 · [Model and result](../science/README.md)

### M07 · What distinguishes the amplitude from the fidelity?

Square the normalized trace before interpreting it as a success probability.

Builds on M06 · [Model and result](../science/README.md)

### M08 · What does cutting a wire represent?

Leave its incoming and outgoing labels open and restore the original contraction by
summing the shared label.

Builds on M02 · [Moving boundaries and the trace bound](../science/contraction.md)

### M09 · Why can index rearrangement change the operator norm?

Keep the same tensor entries while changing which indices describe a row.

Builds on M08 · [Moving boundaries and the trace bound](../science/contraction.md)

### M10 · How are the matrix norms related?

Connect the sum, maximum and squared sum of singular values to rank and to trace
pairings.

Builds on M09 · [Moving boundaries and the trace bound](../science/contraction.md)

### M11 · Which global quantity is needed?

Combine the target permutation and an arbitrary circuit into one cyclic contraction.

Builds on M04, M07, M10 · [Model and result](../science/README.md)

## Developing the result

### M12 · Which inputs remain displaced after a block sweep?

Compose the block rotations with the reverse translation and identify the residual cycle.

Builds on M04, M06 · [Model and result](../science/README.md)

### M13 · How much amplitude does that residual cycle retain?

Count basis strings constant on the cycle and keep one free label.

Builds on M12 · [Model and result](../science/README.md)

### M14 · How does a moving boundary cut a layer?

Assign the gate touching the old endpoint to one side and identify the single sliced
wire.

Builds on M08 · [Moving boundaries and the trace bound](../science/contraction.md)

### M15 · Why do the cuts fit around the entire ring?

Use disjoint gates and equal block spacing to avoid incompatible assignments.

Builds on M14 · [Moving boundaries and the trace bound](../science/contraction.md)

### M16 · Why is each open region unitary?

Order the local gates in time and treat each side input and output as a separate port.

Builds on M15 · [Moving boundaries and the trace bound](../science/contraction.md)

### M17 · Which block receives the corrected top wires?

Sum the displacement of the moving cuts and the final inverse translation.

Builds on M01, M16 · [Moving boundaries and the trace bound](../science/contraction.md)

### M18 · How is the transfer matrix indexed?

Group opposite directions of propagation into a shared row and column label.

Builds on M09, M17 · [Moving boundaries and the trace bound](../science/contraction.md)

### M19 · Why is the squared Hilbert–Schmidt norm fixed?

Sum the same squared entries as for the unitary on the combined ports.

Builds on M18 · [Moving boundaries and the trace bound](../science/contraction.md)

### M20 · How can the operator norm be bounded?

Reshape the two test vectors and factor the trace norm of their tensor product.

Builds on M10, M18 · [Moving boundaries and the trace bound](../science/contraction.md)

### M21 · What is gained by normalizing the side ports?

Turn the transfer factors into contractions with squared Hilbert–Schmidt norm equal to
the local dimension.

Builds on M19, M20 · [Moving boundaries and the trace bound](../science/contraction.md)

### M22 · Why does the cyclic trace retain only one dimension factor?

Bound two factors by their Hilbert–Schmidt norms and all the rest by contractivity.

Builds on M11, M21 · [Moving boundaries and the trace bound](../science/contraction.md)

### M23 · What changes when the ring does not divide evenly?

Trace internal wires in wider blocks and account for their dimensions in the
normalization.

Builds on M13, M22 · [Moving boundaries and the trace bound](../science/contraction.md)

### M24 · Why must every adjacent pair attain equality?

Group a pair together and leave another nonempty product in the trace estimate.

Builds on M22 · [Why every optimizer has a backward shift](../science/equality.md)

### M25 · What are the allowed singular values at equality?

Use equality of the product norm to identify aligned rank-limited partial isometries.

Builds on M24 · [Why every optimizer has a backward shift](../science/equality.md)

### M26 · Why can their bases be chosen consistently?

Use a unitary cyclic product with maximum trace magnitude to remove all but a common
phase.

Builds on M25 · [Why every optimizer has a backward shift](../science/equality.md)

### M27 · What does saturation require of a reshaped vector?

Show that equal nonzero singular values turn every unit vector in the maximizing space
into a scaled isometry.

Builds on M20, M26 · [Why every optimizer has a backward shift](../science/equality.md)

### M28 · How do separate isometries identify one local factor?

Polarize arbitrary linear combinations to show that their ranges are mutually orthogonal
and fill the block.

Builds on M27 · [Why every optimizer has a backward shift](../science/equality.md)

### M29 · What happens when the side wires are closed again?

Track which tensor label stays in the same block and which moves to the preceding one.

Builds on M17, M28 · [Why every optimizer has a backward shift](../science/equality.md)

### M30 · What has the fidelity optimum determined?

Combine the divisible-ring value, the optimizer structure for at least three blocks and
the remaining bounds for other sizes.

Builds on M07, M13, M23, M29 · [Model and result](../science/README.md)

[Reproduce the checks](../verification/README.md) · [Project overview](../README.md)
