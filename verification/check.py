"""Compare dense overlaps, transfer contractions and exhaustive swap schedules."""
from functools import reduce
from itertools import product
import numpy as np


def random_gate(rng):
    v = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    return np.linalg.qr(v)[0]


def reshuffle(gate):
    # The incoming side bit becomes the first top bit.
    # The second gate output supplies the outgoing side bit.
    region = np.einsum("bB,jLik->bjLikB", np.eye(2), gate.reshape([2] * 4))
    return region.reshape(4, 2, 4, 2).transpose(0, 3, 2, 1).reshape(8, 8)


def right_shift(n):
    result = np.zeros((2**n, 2**n))
    for word in range(2**n):
        result[(word >> 1) + ((word % 2) << (n - 1)), word] = 1.0
    return result


def test_contraction():
    rng = np.random.default_rng(34)
    blocks = 3
    shift = right_shift(2 * blocks)
    swap = np.eye(4)[[0, 2, 1, 3]]
    bound = 2**(1 - blocks)
    errors = []
    for i in range(20):
        gates = [swap] * blocks if i == 0 else [random_gate(rng) for _ in range(blocks)]
        corrected = shift.T @ reduce(np.kron, gates)
        reference = np.trace(corrected) / len(corrected)
        transfers = [reshuffle(gate) for gate in gates]
        candidate = np.trace(reduce(np.matmul, transfers)) / len(corrected)
        errors.append(abs(reference - candidate))
        assert abs(reference) <= bound + 1e-12
        if i == 0:
            assert abs(abs(reference) - bound) < 1e-12
            cycle = np.linalg.matrix_power(corrected, blocks)
            assert np.linalg.norm(cycle - np.eye(len(corrected))) < 1e-12
    print(f"Maximum trace discrepancy {max(errors):.3g}")
    assert max(errors) < 1e-12


def matchings(n):
    for mask in product((0, 1), repeat=n):
        if all(not (mask[j] * mask[j - 1]) for j in range(n)):
            yield [(j, (j + 1) % n) for j in range(n) if mask[j]]


def amplitude(n, layers):
    perm = list(range(n))
    for layer in layers:
        for j, k in layer:
            perm[j], perm[k] = perm[k], perm[j]
    perm = perm[1:] + perm[:1]
    seen = set()
    cycles = 0
    for i in range(n):
        if i not in seen:
            cycles += 1
            while i not in seen:
                seen.add(i)
                i = perm[i]
    return 2**(cycles - n)


if __name__ == "__main__":
    test_contraction()
    for n, depth in [(6, 1), (9, 2), (8, 3)]:
        best = max(amplitude(n, layers) for layers in product(matchings(n), repeat=depth))
        print(f"n = {n}, depth = {depth}, best swap amplitude {best}")
        assert best == 2**(1 - n // (depth + 1))
