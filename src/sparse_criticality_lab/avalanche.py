from __future__ import annotations

from collections import Counter, deque
from typing import Iterable

from .graph import SparseGraph


def avalanche_sizes(graph: SparseGraph, seeds: Iterable[str], *, threshold: float = 0.2, max_steps: int = 10_000) -> list[int]:
    sizes: list[int] = []
    for seed in seeds:
        seen = {seed}
        queue: deque[str] = deque([seed])
        potential: dict[str, float] = {}
        steps = 0
        while queue and steps < max_steps:
            node = queue.popleft()
            steps += 1
            for neighbour, weight in graph.links.get(node, {}).items():
                if neighbour in seen:
                    continue
                potential[neighbour] = potential.get(neighbour, 0.0) + weight
                if potential[neighbour] >= threshold:
                    seen.add(neighbour)
                    queue.append(neighbour)
        sizes.append(len(seen))
    return sizes


def histogram(values: Iterable[int]) -> dict[int, int]:
    return dict(sorted(Counter(values).items()))


def branching_ratio(graph: SparseGraph, *, threshold: float = 0.2) -> float:
    nodes = graph.nodes()
    if not nodes:
        return 0.0
    active_edges = 0
    for node in nodes:
        active_edges += sum(1 for weight in graph.links.get(node, {}).values() if weight >= threshold)
    return active_edges / len(nodes)
