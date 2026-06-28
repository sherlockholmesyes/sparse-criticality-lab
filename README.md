# Sparse Criticality Lab

Small experiments for sparse, event-driven memory graphs.

The package focuses on public research primitives:

- sparse weighted graph updates;
- mixed-sign excitation/inhibition links;
- avalanche cascade measurement;
- simple branching-ratio and histogram summaries;
- associative-recall efficiency probes.

It contains no private datasets, private memory, agent identities, or internal method files.

## Install from source

```bash
python -m pip install -e .
python -m pytest
```

## Example

```python
from sparse_criticality_lab import SparseGraph, avalanche_sizes

graph = SparseGraph()
for sample in [["ship", "moves", "zone"], ["ship", "fires", "shell"]]:
    graph.hebbian_update(sample, amount=0.2)
graph.add_inhibition(rate=0.25, amount=0.1)
print(avalanche_sizes(graph, ["ship", "zone"], threshold=0.15))
```

## License

Apache-2.0.

