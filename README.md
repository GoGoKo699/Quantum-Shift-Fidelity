# Fidelity of a shallow quantum shift

**How closely can a shallow circuit translate a completely full ring?**

A one-site translation moves each input only a single step. A circuit nevertheless needs
somewhere to put the information moving back across each boundary. On a ring of
$`n=K(d+1)`$ sites of dimension $`q`$, the best entanglement fidelity at depth $`d`$ is

```math
F_{\max}=q^{-2(K-1)}.
```

**Independent rotations of consecutive blocks attain the bound.** For $`K\ge3`$ every
maximizing circuit, after undoing the target translation, shifts one $`q`$-level factor
backward in suitable local block coordinates. All the other factors stay still.

Each layer consists of disjoint nearest-neighbor gates. No auxiliary rail or measurement
is available. For other ring sizes the ceiling and floor of the block count give separate
bounds.

## Why do the boundaries have to be treated together?

Move every block boundary left by one site per layer. The trace becomes a cycle of
matrices whose norms are fixed or bounded by local unitarity. At equality their singular
spaces reveal what must flow through each cut.

## Read the argument

- [Model, main result and example](science/README.md)
- [Moving boundaries and the trace bound](science/contraction.md)
- [Why every optimizer has a backward shift](science/equality.md)
- [Learning map and guided reading](learning/README.md)
- [Related results and bibliography](references/README.md)
- [Question index](llms.txt)

## Reproduce the checks

Compare the cyclic contraction with direct traces and exhaust small swap circuits. Run
these commands from the project root with Python 3.12.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

See the [verification guide](verification/README.md) for the comparison and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
