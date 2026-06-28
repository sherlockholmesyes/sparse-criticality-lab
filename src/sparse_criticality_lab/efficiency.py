from __future__ import annotations

from .avalanche import avalanche_sizes
from .graph import SparseGraph


def recall_efficiency(graph: SparseGraph, cues: list[str], targets: set[str], *, threshold: float = 0.2) -> dict[str, float]:
    touched = 0
    recalled: set[str] = set()
    for cue in cues:
        touched += len(graph.links.get(cue, {}))
        for neighbour, weight in graph.links.get(cue, {}).items():
            if weight >= threshold:
                recalled.add(neighbour)
    hits = len(recalled & targets)
    possible = max(1, len(targets))
    touches = max(1, touched)
    return {
        "accuracy": hits / possible,
        "touches": float(touched),
        "accuracy_per_touch": (hits / possible) / touches,
        "mean_avalanche": sum(avalanche_sizes(graph, cues, threshold=threshold)) / max(1, len(cues)),
    }

