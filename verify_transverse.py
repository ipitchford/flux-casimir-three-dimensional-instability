#!/usr/bin/env python3
"""Check the transverse trace by explicit matrices, using exact rational arithmetic."""
from fractions import Fraction as Q
from itertools import combinations


def require(condition, message):
    """Fail explicitly; verification remains active under Python -O."""
    if not condition:
        raise RuntimeError(message)

N = 7
P = 3


def generators():
    """Orthogonal basis for real symmetric, traceless 7 by 7 matrices."""
    for i, j in combinations(range(N), 2):
        yield {(i, j): 1, (j, i): 1}, 2
    for j in range(1, N):
        entries = {(i, i): 1 for i in range(j)}
        entries[j, j] = -j
        yield entries, j * (j + 1)


def exterior_action(entries, coeffs):
    # Differentiate the induced action on a wedge of P basis vectors.
    result = {}
    for source, coeff in coeffs.items():
        for slot, index in enumerate(source):
            for row in range(N):
                matrix_element = entries.get((row, index), 0)
                if not matrix_element or (row != index and row in source):
                    continue
                indices = [*source]
                indices[slot] = row
                inversions = sum(a > b for a, b in combinations(indices, 2))
                target = tuple(sorted(indices))
                result[target] = result.get(target, 0) + (-1)**inversions * matrix_element * coeff
    return result


def flow_vector(entries, vector):
    return [sum(entries.get((i, j), 0) * z for j, z in enumerate(vector))
            for i in range(N)]


def dot(v, w):
    return sum(a * b for a, b in zip(v, w))


def check_forms():
    vectors = list(combinations(range(N), P))
    basis_forms = [{idx: 1} for idx in vectors]
    # Test all off-diagonal terms of the quadratic form by polarization.
    test_forms = basis_forms + [{i: 1, j: 1} for i, j in combinations(vectors, 2)]
    for form in test_forms:
        trace = Q(0)
        for entries, squared_norm in generators():
            action = exterior_action(entries, form)
            trace += Q(4 * sum(v*v for v in action.values()), squared_norm)
        require(trace == Q(216, 7) * sum(v*v for v in form.values()), 'exterior-cube quadratic form')
    print(f"Exterior-cube Hessian trace 216/7 verified on all {len(test_forms)} basis/polarisation tests.")


def check_windings():
    # Components along e and W in an orthonormal basis. No lattice alignment needed.
    s = Q(11, 2)
    probes = [(1, [0]*N), (0, [1, 2, 3, 0, 0, 0, 0]), (2, [3, 1, -1, 5, 0, -4, 6]),
              (-3, [4, 1, 7, 1, 8, -2, -8])]
    for e_component, w in probes:
        length_squared = e_component**2 + dot(w, w)
        t = Q(dot(w, w), length_squared)
        trace = Q(0)
        for entries, squared_norm in generators():
            sw = flow_vector(entries, w)
            q1 = Q(2 * dot(w, sw), length_squared)
            q2 = Q(4 * dot(sw, sw), length_squared)
            trace += (s*(s+1)*q1*q1 - s*q2)/squared_norm
        expected = Q(22, 7) * (39*t*t - 27*t)
        require(trace == expected, 'transverse winding derivative')
    print("Winding transverse trace verified at four rational directions, including t=0 and 1.")


if __name__ == "__main__":
    check_forms()
    check_windings()
