"""Finite integer checks of current, energy, restart and half-open inversion."""

from bisect import bisect_right
from itertools import product

# A unit is scaled by 64 so every halving in the enumerated histories is exact.
UNIT = 64


def half(value):
    assert value % 2 == 0
    return value // 2


def boundary_at(boundaries, index):
    period, residue = divmod(index, len(boundaries))
    return boundaries[residue] + period * len(boundaries) * UNIT


def hit_boundaries(boundaries, site):
    size = len(boundaries)
    mid = half(boundary_at(boundaries, site) + boundary_at(boundaries, site + 1))
    boundaries[site] = mid
    boundaries[(site + 1) % size] = mid - (size * UNIT if site + 1 == size else 0)


def locate(boundaries, label):
    """The last boundary <= label, even at repeated boundaries and across seams."""
    size = len(boundaries)
    period, offset = divmod(label - boundaries[0], size * UNIT)
    index = bisect_right(boundaries, boundaries[0] + offset) - 1 + period * size
    assert boundary_at(boundaries, index) <= label < boundary_at(boundaries, index + 1)
    return index


def check_inverse(boundaries):
    right_events = left_events = 0
    for boundary in boundaries:
        for offset in (-1, 0, 1):
            y = boundary + offset
            index = locate(boundaries, y)
            m = y // UNIT
            for radius in (1, 2):
                if index > m + radius:
                    test = m + radius + 1
                    assert boundary_at(boundaries, test) <= y < (m + 1) * UNIT
                    assert boundary_at(boundaries, test) - test * UNIT < -radius * UNIT
                    right_events += 1
                if index < m - radius:
                    test = m - radius
                    assert boundary_at(boundaries, test) > y >= m * UNIT
                    assert boundary_at(boundaries, test) - test * UNIT > radius * UNIT
                    left_events += 1
    return right_events, left_events


def check_history(size, labels):
    mass = [UNIT] * size
    currents = [0] * size
    boundaries = [i * UNIT for i in range(size)]
    for step, site in enumerate(labels):
        if step == 2:
            anchor = boundaries[0]
            split_current = currents.copy()
            rebuilt = [0]
            for parcel in mass[:-1]:
                rebuilt.append(rebuilt[-1] + parcel)
            restart = rebuilt.copy()
        transfer = half(mass[site])
        left, right = (site - 1) % size, (site + 1) % size
        mass[site] = 0
        mass[left] += transfer
        mass[right] += transfer
        currents[left] -= transfer
        currents[site] += transfer
        hit_boundaries(boundaries, site)
        if step >= 2:
            hit_boundaries(rebuilt, site)
            for k in range(size):
                assert rebuilt[k] == boundaries[k] - anchor
                assert rebuilt[k] == k * UNIT - currents[k-1] + split_current[-1]
                assert rebuilt[k] == restart[k] - currents[k-1] + split_current[k-1]
        for k in range(size):
            assert boundary_at(boundaries, k + 1) - boundaries[k] == mass[k]
            assert boundaries[k] == k * UNIT - currents[k-1]

    check_inverse(rebuilt)
    for bond, forward in enumerate(currents):
        weights = [UNIT * (k == bond) for k in range(size)]
        running = quadratic = 0
        for site in reversed(labels):
            differences = [weights[i] - weights[i - 1] for i in range(size)]
            assert sum(differences) == 0  # conditional uniform average
            delta = half(differences[site])
            running += delta
            quadratic += delta * delta
            average = half(weights[site] + weights[site-1])
            weights[site] = weights[site-1] = average
            assert 2 * quadratic + sum(w * w for w in weights) == UNIT**2
            assert sum(weights) == UNIT and min(weights) >= 0
        assert running == forward


def main():
    total = 0
    for size, horizon in ((4, 5), (5, 4)):
        for history in product(range(size), repeat=horizon):
            check_history(size, history)
            total += 1
    # Exercise strict tail events and ties on illustrative lifted boundary fields.
    # The argument only requires monotonicity for this deterministic implication.
    right, left = check_inverse([-4 * UNIT, -4 * UNIT, -2 * UNIT, -UNIT])
    extra_right, extra_left = check_inverse([4 * UNIT, 4 * UNIT, 6 * UNIT, 7 * UNIT])
    assert right + extra_right > 0 and left + extra_left > 0
    starts = [0, UNIT, 2 * UNIT, 3 * UNIT]
    assert locate(starts, 5 * UNIT // 4) == 1
    for site in (0, 1):
        hit_boundaries(starts, site)
    assert starts == [UNIT//2, 5*UNIT//4, 5*UNIT//4, 3*UNIT]
    assert locate(starts, 5 * UNIT // 4) == 2
    print(f"{total} histories checked on cycles of sizes 4 and 5 at every bond.")
    print("Forward mass, reverse current, exact quadratic budget and restart passed.")
    print("Half-open inverse, coincident boundaries and both strict tail events passed.")


if __name__ == "__main__":
    main()
