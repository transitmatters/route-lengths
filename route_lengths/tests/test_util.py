from route_lengths.util import pairwise


def test_pairwise_yields_consecutive_pairs():
    assert list(pairwise(["a", "b", "c"])) == [("a", "b"), ("b", "c")]


def test_pairwise_yields_nothing_for_fewer_than_two_items():
    assert list(pairwise([])) == []
    assert list(pairwise(["a"])) == []
