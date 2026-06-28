from sparse_criticality_lab import SparseGraph, avalanche_sizes, branching_ratio, recall_efficiency


def test_avalanche_grows_along_positive_links() -> None:
    graph = SparseGraph()
    graph.hebbian_update(["a", "b", "c"], amount=0.3)
    assert avalanche_sizes(graph, ["a"], threshold=0.2)[0] == 3


def test_inhibition_reduces_cascade() -> None:
    graph = SparseGraph()
    graph.hebbian_update(["a", "b", "c", "d"], amount=0.4)
    before = avalanche_sizes(graph, ["a"], threshold=0.2)[0]
    graph.set_weight("a", "b", -0.5)
    graph.set_weight("a", "c", -0.5)
    after = avalanche_sizes(graph, ["a"], threshold=0.2)[0]
    assert after < before


def test_branching_and_efficiency_metrics() -> None:
    graph = SparseGraph.random_ring(20, 2, weight=0.3)
    assert branching_ratio(graph, threshold=0.2) > 0
    result = recall_efficiency(graph, ["n0"], {"n1", "n2"}, threshold=0.2)
    assert result["touches"] > 0
    assert result["accuracy_per_touch"] >= 0

