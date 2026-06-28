from __future__ import annotations

import hashlib
import random
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Iterable


def _stable_unit_interval(seed: str) -> float:
    digest = hashlib.blake2b(seed.encode("utf-8"), digest_size=8).digest()
    return int.from_bytes(digest, "big") / float(2**64 - 1)


@dataclass
class SparseGraph:
    min_weight: float = -2.0
    max_weight: float = 2.0
    links: dict[str, dict[str, float]] = field(default_factory=lambda: defaultdict(dict))

    def nodes(self) -> set[str]:
        out = set(self.links)
        for neighbours in self.links.values():
            out.update(neighbours)
        return out

    def weight(self, a: str, b: str) -> float:
        return self.links.get(a, {}).get(b, 0.0)

    def set_weight(self, a: str, b: str, value: float) -> None:
        value = max(self.min_weight, min(self.max_weight, value))
        if abs(value) < 1e-12:
            self.links.get(a, {}).pop(b, None)
            self.links.get(b, {}).pop(a, None)
            return
        self.links[a][b] = value
        self.links[b][a] = value

    def add_weight(self, a: str, b: str, delta: float) -> None:
        if a == b:
            return
        self.set_weight(a, b, self.weight(a, b) + delta)

    def hebbian_update(self, active: Iterable[str], *, amount: float = 0.1) -> None:
        items = list(dict.fromkeys(active))
        for i, a in enumerate(items):
            for b in items[i + 1 :]:
                self.add_weight(a, b, amount)

    def decay(self, *, factor: float = 0.98, prune_below: float = 0.01) -> None:
        for a in list(self.links):
            for b, value in list(self.links[a].items()):
                if a > b:
                    continue
                new_value = value * factor
                if abs(new_value) < prune_below:
                    new_value = 0.0
                self.set_weight(a, b, new_value)

    def add_inhibition(self, *, rate: float = 0.2, amount: float = 0.2, salt: str = "default") -> None:
        for a in list(self.links):
            for b, value in list(self.links[a].items()):
                if a > b or value <= 0:
                    continue
                if _stable_unit_interval(f"{salt}:{a}:{b}") < rate:
                    self.set_weight(a, b, -abs(amount))

    @classmethod
    def random_ring(cls, n: int, degree: int, *, weight: float = 0.2, seed: int = 1) -> "SparseGraph":
        rng = random.Random(seed)
        graph = cls()
        nodes = [f"n{i}" for i in range(n)]
        for i, a in enumerate(nodes):
            for d in range(1, degree + 1):
                graph.set_weight(a, nodes[(i + d) % n], weight)
            for _ in range(max(0, degree // 2)):
                graph.set_weight(a, rng.choice(nodes), weight)
        return graph

