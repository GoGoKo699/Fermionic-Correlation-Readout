"""Exhaustive small-line checks of signed Majorana rematching."""

from fractions import Fraction
from itertools import product


def perfect_matchings(vertices):
    if not vertices:
        yield ()
        return
    left = vertices[0]
    for index, right in enumerate(vertices[1:], 1):
        remainder = vertices[1:index] + vertices[index + 1 :]
        for tail in perfect_matchings(remainder):
            yield ((left, right),) + tail


def signed_matching_action(edges, signs, basis_state):
    """Apply the product of signed i γ_a γ_b in the Jordan–Wigner basis."""
    phase = 1
    for (left, right), sign in reversed(tuple(zip(edges, signs))):
        phase *= 1j * sign
        for majorana in (right, left):
            site, axis = divmod(majorana, 2)
            if (basis_state & ((1 << site) - 1)).bit_count() % 2:
                phase = -phase
            if axis:
                phase *= -1j if basis_state & (1 << site) else 1j
            basis_state ^= 1 << site
    return basis_state, phase


def permutation_sign(indices):
    visited = set()
    cycles = 0
    for start in range(len(indices)):
        if start in visited:
            continue
        cycles += 1
        index = start
        while index not in visited:
            visited.add(index)
            index = indices[index]
    return (-1) ** (len(indices) - cycles)


def link_loads(edges, sites):
    return tuple(
        sum(left // 2 <= cut < right // 2 for left, right in edges)
        for cut in range(sites - 1)
    )


def check_report_contrasts():
    cases = 0
    for flip_probability in (Fraction(0), Fraction(1, 8), Fraction(1, 4)):
        for report_count in range(9):
            mean = Fraction(0)
            for flip_pattern in product((0, 1), repeat=report_count):
                flips = sum(flip_pattern)
                probability = flip_probability**flips * (1 - flip_probability)**(
                    report_count - flips
                )
                mean += (-1) ** flips * probability
            assert mean == (1 - 2 * flip_probability) ** report_count
            cases += 1
    print(f"PASS: {cases} exact independent-report parity contrast checks")


def check():
    identity_count = 0
    routing_count = 0
    shared_site_count = 0
    relieved_cut_count = 0
    for sites in range(1, 5):
        for original in perfect_matchings(tuple(range(2 * sites))):
            for inclusion in product((False, True), repeat=sites):
                selected = tuple(edge for edge, keep in zip(original, inclusion) if keep)
                endpoints = tuple(vertex for edge in selected for vertex in edge)
                sorted_endpoints = sorted(endpoints)
                rematched = tuple(zip(sorted_endpoints[::2], sorted_endpoints[1::2]))
                ranks = {vertex: rank for rank, vertex in enumerate(sorted_endpoints)}
                change = permutation_sign(tuple(ranks[vertex] for vertex in endpoints))
                assert max(link_loads(rematched, sites), default=0) <= 1
                total_links = sum(right // 2 - left // 2 for left, right in rematched)
                assert total_links <= sites - 1
                assert total_links + len(rematched) <= 2 * sites - 1
                routing_count += 1
                if max(link_loads(selected, sites), default=0) > 1:
                    relieved_cut_count += 1
                for site in range(sites):
                    local_edges = [
                        (left, right)
                        for left, right in rematched
                        if left // 2 <= site <= right // 2
                    ]
                    assert len(local_edges) <= 2
                    if len(local_edges) == 2:
                        first, second = local_edges
                        assert first[0] // 2 < site == first[1] // 2
                        assert second[0] // 2 == site < second[1] // 2
                        assert first[1] != second[0]
                        shared_site_count += 1
                for signs in product((-1, 1), repeat=len(selected)):
                    sign = change * (-1) ** signs.count(-1)
                    for basis_state in range(1 << sites):
                        original_state, original_phase = signed_matching_action(
                            selected, signs, basis_state
                        )
                        rematched_state, rematched_phase = signed_matching_action(
                            rematched, (1,) * len(rematched), basis_state
                        )
                        assert original_state == rematched_state
                        assert original_phase == sign * rematched_phase
                        identity_count += 1
    assert shared_site_count > 0
    assert relieved_cut_count > 0
    print(f"PASS: {identity_count:,} signed Jordan–Wigner basis identities")
    print(f"PASS: {routing_count:,} rematched schedules with maximum link load one")
    print(f"PASS: {shared_site_count:,} shared-site cases with distinct Majorana endpoints")
    print(f"PASS: {relieved_cut_count:,} schedules with original link congestion above one")
    check_report_contrasts()


if __name__ == "__main__":
    check()
