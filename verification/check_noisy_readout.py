"""Check station routing, Majorana signs and the noisy-record reduction."""

from collections import Counter
from fractions import Fraction


def bilinear(left, right):
    assert left != right
    return (1, (left, right)) if left < right else (3, (right, left))


def route(start, end, initial_mode, port):
    step = 1 if end >= start else -1
    return [initial_mode] + [(site, port) for site in range(start + step, end + step, step)]


def routed_measurement(distance, depth):
    left_station = min(depth, distance)
    right_station = max(left_station, distance - depth)
    left_data = route(0, left_station, (0, 0), 1)
    right_data = route(distance, right_station, (distance, 0), 2)
    traversals = [left_data, right_data]
    bell_pairs = []
    previous = left_station
    while previous < right_station:
        following = min(previous + 2 * depth, right_station)
        middle = (previous + following) // 2
        left = route(middle, previous, (middle, len(traversals) + 1), len(traversals) + 1)
        right = route(middle, following, (middle, len(traversals) + 2), len(traversals) + 2)
        traversals.extend((left, right))
        bell_pairs.append((left, right))
        previous = following

    modes = sorted({mode for traversal in traversals for mode in traversal})
    source_at = {mode: mode for mode in modes}
    ports_per_site = Counter(site for site, local_mode in modes if local_mode != 0)
    assert max(ports_per_site.values(), default=0) <= 4
    assert max(map(len, traversals)) <= depth + 1
    assert sum(len(path) - 1 for path in traversals) == distance
    for step in range(depth):
        swaps = [path[step:step + 2] for path in traversals if step + 1 < len(path)]
        assert len({mode for pair in swaps for mode in pair}) == 2 * len(swaps)
        assert all(abs(left[0] - right[0]) == 1 for left, right in swaps)
        assert len({min(left[0], right[0]) for left, right in swaps}) == len(swaps)
        for left, right in swaps:
            source_at[left], source_at[right] = source_at[right], source_at[left]
    assert all(source_at[path[-1]] == path[0] for path in traversals)
    assert len(bell_pairs) + 1 == max(1, (distance + 2 * depth - 1) // (2 * depth))
    return left_data, right_data, bell_pairs, modes, source_at


def check_routed_sign(distance, depth, endpoint_axes, multiply, product):
    left, right, bells, modes, source_at = routed_measurement(distance, depth)
    numbering = {mode: position for position, mode in enumerate(modes)}

    def label(mode, axis):
        return 2 * numbering[mode] + axis

    def source(index):
        return label(source_at[modes[index // 2]], index % 2)

    u, v = label(left[-1], endpoint_axes[0]), label(right[-1], endpoint_axes[1])
    selected = [u]
    stabilizers = []
    for left_half, right_half in bells:
        l = label(left_half[-1], 0)
        r = label(right_half[-1], 1)
        selected.extend((l, r))
        stabilizers.append(bilinear(source(l), source(r)))
    selected.append(v)
    station_reports = []
    compiler_sign = 1
    for a, b in zip(selected[::2], selected[1::2]):
        assert modes[a // 2][0] == modes[b // 2][0]
        if a // 2 == b // 2:
            raw = bilinear(source(a - a % 2), source(a - a % 2 + 1))
        else:
            # Rotate the companion of a into b, and b into the negative of
            # that companion. The occupation of a's mode is the raw report.
            images = (a, b) if a % 2 == 0 else (b, a)
            raw = bilinear(*map(source, images))
        station_reports.append(raw)
        compiler_sign *= (-1) ** (a % 2)
    target = bilinear(source(u), source(v))
    for i, left_report in enumerate(station_reports):
        for right_report in station_reports[i + 1:]:
            assert multiply(left_report, right_report) == multiply(right_report, left_report)

    # Each locally prepared even Bell state has eigenvalue -1 for i*l*r.
    # Taking its expectation after using the operator identity supplies the
    # second factor (-1)**len(bells) in the classical parity score.
    correction = (0 if compiler_sign == 1 else 2, ())
    assert product([correction, *station_reports, *stabilizers]) == target
    assert all(len(set(report[1])) == 2 for report in station_reports)


def solve(matrix, vector):
    """Solve a small nonsingular rational system by elimination."""
    augmented = [list(row) + [value] for row, value in zip(matrix, vector)]
    size = len(augmented)
    for pivot in range(size):
        found = next(row for row in range(pivot, size) if augmented[row][pivot])
        augmented[pivot], augmented[found] = augmented[found], augmented[pivot]
        divisor = augmented[pivot][pivot]
        augmented[pivot] = [value / divisor for value in augmented[pivot]]
        for row in range(size):
            factor = augmented[row][pivot]
            if row != pivot and factor:
                augmented[row] = [a - factor * b for a, b in zip(augmented[row], augmented[pivot])]
    return [row[-1] for row in augmented]


def check_saturating_chain(stations, eta):
    """Condition a signed covariance matching on a chain of vacuum modes."""
    ancillary = 4 * (stations - 1)
    size = 4 + ancillary
    cov = [[Fraction() for _ in range(size)] for _ in range(size)]
    vacuum = [[Fraction() for _ in range(ancillary)] for _ in range(ancillary)]
    for left in range(0, ancillary, 2):
        vacuum[left][left + 1], vacuum[left + 1][left] = -1, 1
    for axis in (0, 1):
        chain = [axis]
        for station in range(stations - 1):
            mode = 4 + 4 * station + 2 * axis
            chain.extend((mode, mode + 1))
        chain.append(2 + axis)
        for left, right in zip(chain[::2], chain[1::2]):
            cov[left][right], cov[right][left] = Fraction(1), Fraction(-1)
    assert all(sum(value * value for value in row) == 1 for row in cov)
    schur_rhs = cov[2][4:]
    matrix = [[eta * cov[a + 4][b + 4] + vacuum[a][b] for b in range(ancillary)]
              for a in range(ancillary)]
    solution = solve(matrix, schur_rhs)
    response = eta * cov[0][2] + eta**2 * sum(a * b for a, b in zip(cov[0][4:], solution))
    assert abs(response) == eta**stations


def check_garbling(contrast):
    baseline = [Fraction(1, 3)] * 3
    response = [-contrast, contrast / 4, 3 * contrast / 4]
    for theta in (Fraction(-1), Fraction(-2, 7), Fraction(), Fraction(4, 5), Fraction(1)):
        result = [Fraction()] * len(baseline)
        for sign in (-1, 1):
            sign_probability = (1 + sign * contrast * theta) / 2
            kernel = [weight * (1 + sign * slope / contrast)
                      for weight, slope in zip(baseline, response)]
            assert min(kernel) >= 0 and sum(kernel) == 1
            for index, probability in enumerate(kernel):
                result[index] += sign_probability * probability
        assert result == [weight * (1 + theta * slope) for weight, slope in zip(baseline, response)]


def check(multiply, product):
    routes = 0
    for depth in range(1, 9):
        for distance in range(1, 29):
            for axes in ((0, 0), (0, 1), (1, 0), (1, 1)):
                check_routed_sign(distance, depth, axes, multiply, product)
                routes += 1
        check_routed_sign(0, depth, (0, 1), multiply, product)
        routes += 1
    print(f"PASS: {routes:,} routed terminal schedules with correct Majorana signs")

    certificates = 0
    for stations in range(1, 9):
        for eta in (Fraction(), Fraction(1, 11), Fraction(3, 7), Fraction(13, 14), Fraction(1)):
            check_saturating_chain(stations, eta)
            if eta:
                check_garbling(eta**stations)
            certificates += 1
    print(f"PASS: {certificates} exact vacuum-conditioning contrasts and 160 garbled Bernoulli laws")
