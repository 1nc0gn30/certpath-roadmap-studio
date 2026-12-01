"""Unit tests for shared prerequisite chain intersection."""

import pytest

from certpath_roadmap_studio.dag_engine import shared_prerequisites


def test_partial_overlap_preserves_order():
    out = shared_prerequisites(["a", "b", "c"], ["b", "c", "d"])
    assert out["shared"] == ["b", "c"]
    assert out["only_a"] == ["a"]
    assert out["only_b"] == ["d"]
    assert out["shared_count"] == 2
    assert out["overlap_ratio"] == pytest.approx(2 / 4)


def test_accepts_dict_entries_and_dedupes():
    out = shared_prerequisites([{"id": "a"}, {"id": "a"}, {"id": "b"}], ["b", "a"])
    assert out["shared"] == ["a", "b"]
    assert out["only_a"] == []
    assert out["only_b"] == []


def test_empty_and_garbage_inputs():
    assert shared_prerequisites([], [])["overlap_ratio"] == 0.0
    assert shared_prerequisites(None, None)["shared"] == []
    assert shared_prerequisites("junk", 42)["only_a"] == []
    assert shared_prerequisites([None, 7, ""], [{}])["shared"] == []


def test_disjoint_chains():
    out = shared_prerequisites(["a"], ["b"])
    assert out["shared"] == []
    assert out["overlap_ratio"] == 0.0
    assert out["only_a"] == ["a"]
    assert out["only_b"] == ["b"]
