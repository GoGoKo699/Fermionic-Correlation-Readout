"""Run the path, scheduling, fidelity and noisy-readout checks."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random

from check_dimer_fidelity import check as check_dimer_fidelity
from check_noisy_readout import check as check_noisy_readout
from schedule import Schedule, site


def multiply(first, second):
    """Multiply ordered Majorana monomials with phase stored modulo four."""
    phase = (first[0] + second[0]) % 4
    crossings = sum(a > b for a in first[1] for b in second[1])
    indices = tuple(sorted(set(first[1]) ^ set(second[1])))
    return (phase + 2 * crossings) % 4, indices


def product(monomials):
    result = (0, ())
    for term in monomials:
        result = multiply(result, term)
    return result


def check_paths():
    for length in range(33):
        # Sort the selected Majoranas in their order along the path. Modes
        # and unused Majoranas only change the gaps between these labels.
        reports = [(1, (2 * j, 2 * j + 1)) for j in range(length + 1)]
        stabilizers = [(1, (2 * j + 1, 2 * j + 2)) for j in range(length)]
        target = (1, (0, 2 * length + 1))
        for a, b in combinations(reports, 2):
            assert multiply(a, b) == multiply(b, a)
        assert product(reports) == product([target, *stabilizers])
        assert product(reports + stabilizers) == target
    print("Path products and terminal commutation verified for 0–32 links.")


def cut_congestion(n, targets):
    return max(
        (sum(site(left) <= cut < site(right) for left, right in targets)
         for cut in range(n - 1)),
        default=0,
    )


def check_schedule(n, targets, width, depth, exhaustive=False):
    schedule = Schedule(n, targets, width, depth)
    if not targets:
        assert not schedule.draw(Random(3))
        return
    load = cut_congestion(n, targets)
    assert schedule.color_count <= 2 * load + 1
    assert schedule.rail_count <= width * depth
    for a, b in combinations(schedule.targets, 2):
        if schedule.colors[a] == schedule.colors[b]:
            assert site(a[1]) < site(b[0]) or site(b[1]) < site(a[0])
    counts = Counter()
    if exhaustive:
        total = comb(schedule.color_count, schedule.rail_count)
        for colors in combinations(range(schedule.color_count), schedule.rail_count):
            kept = schedule.retain(colors)
            endpoints = [endpoint for pair in kept for endpoint in pair]
            assert len(set(endpoints)) == len(endpoints)
            counts.update(kept)
    for pair in schedule.targets:
        probability = schedule.inclusion(pair)
        assert probability >= Fraction(schedule.rail_count, 2 * schedule.color_count)
        if exhaustive:
            assert probability == Fraction(counts[pair], total)


def check_schedules():
    check_schedule(1, [], 1, 1, exhaustive=True)
    for mask in range(1, 64):
        choices = tuple(combinations(range(4), 2))
        targets = [pair for pos, pair in enumerate(choices) if (mask >> pos) & 1]
        check_schedule(2, targets, 2, 2, exhaustive=True)
    # A fully congested matching samples multiple colors with no collisions.
    check_schedule(34, [(2 * j, 2 * (j + 17)) for j in range(17)], 2, 1, True)
    # One mixed-degree graph attains a nontrivial collision penalty for a
    # target whose endpoints lie inside a highly congested band.
    matching = [(2 * j, 2 * (j + 40)) for j in range(40)]
    check_schedule(80, matching + [(0, 82), (2, 80)], 2, 2)
    rng = Random(20261130)
    for n in range(3, 10):
        choices = tuple(combinations(range(2 * n), 2))
        for _ in range(30):
            targets = rng.sample(choices, rng.randint(1, len(choices)))
            check_schedule(n, targets, rng.randint(1, 4), rng.randint(1, 5))
    print("Interval coloring, gate budgets and inclusion probabilities verified.")


if __name__ == "__main__":
    check_paths()
    check_schedules()
    check_dimer_fidelity()
    check_noisy_readout(multiply, product)
