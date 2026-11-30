"""Reference scheduler for a target list of Majorana index pairs."""

from collections import defaultdict
from fractions import Fraction
from heapq import heappop, heappush
from math import comb


def site(majorana):
    """Two consecutive Majorana indices belong to the same data mode."""
    return majorana // 2


def interval_colors(targets):
    """Color closed site intervals using the minimum number of colors."""
    free_colors = []
    active = []
    colors = {}
    color_count = 0
    order = sorted(targets, key=lambda pair: (site(pair[0]), site(pair[1]), pair))
    for pair in order:
        left, right = map(site, pair)
        while active and active[0][0] < left:
            _, finished_color = heappop(active)
            heappush(free_colors, finished_color)
        if free_colors:
            color = heappop(free_colors)
        else:
            color = color_count
            color_count += 1
        colors[pair] = color
        heappush(active, (right, color))
    return colors, color_count


class Schedule:
    """The independent random color sampling used for one input copy."""

    def __init__(self, mode_count, pairs, link_width, link_layers):
        if mode_count < 1 or link_width < 1 or link_layers < 1:
            raise ValueError("mode count, link width and link layers must be positive")
        self.targets = tuple(sorted({tuple(sorted(pair)) for pair in pairs}))
        self.by_endpoint = defaultdict(list)
        for pair in self.targets:
            left, right = pair
            if left < 0 or right >= 2 * mode_count or left == right:
                raise ValueError(f"invalid Majorana pair: {pair}")
            self.by_endpoint[left].append(pair)
            self.by_endpoint[right].append(pair)

        self.degree = max(map(len, self.by_endpoint.values()), default=0)
        self.colors, self.color_count = interval_colors(self.targets)
        self.rail_count = 0
        if self.targets:
            self.rail_count = min(
                link_width * link_layers,
                self.color_count,
                max(1, self.color_count // (8 * self.degree)),
            )

    def retain(self, colors):
        """Drop every selected pair with a selected Majorana conflict."""
        colors = set(colors)
        return tuple(
            pair for pair in self.targets
            if self.colors[pair] in colors
            and all(
                other == pair or self.colors[other] not in colors
                for endpoint in pair
                for other in self.by_endpoint[endpoint]
            )
        )

    def inclusion(self, pair):
        """Probability that a specified canonical pair is retained."""
        color = self.colors[pair]
        conflicts = {
            self.colors[other]
            for endpoint in pair
            for other in self.by_endpoint[endpoint]
            if other != pair
        }
        if color in conflicts:
            raise ValueError("coloring has a shared-endpoint conflict")
        choices = comb(self.color_count - 1 - len(conflicts), self.rail_count - 1)
        return Fraction(choices, comb(self.color_count, self.rail_count))

    def draw(self, generator):
        colors = generator.sample(range(self.color_count), self.rail_count)
        return self.retain(colors)
