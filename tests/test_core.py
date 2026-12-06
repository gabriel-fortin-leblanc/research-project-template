"""Tests of projectname.core."""

import numpy as np
import pytest

from projectname.core import empirical_risk, make_rng


def test_rng_is_reproducible():
    first = make_rng(20260101, 3).normal(size=5)
    second = make_rng(20260101, 3).normal(size=5)
    np.testing.assert_array_equal(first, second)


def test_rng_streams_differ():
    first = make_rng(20260101, 0).normal(size=5)
    second = make_rng(20260101, 1).normal(size=5)
    assert not np.allclose(first, second)


def test_empirical_risk():
    mean, stderr = empirical_risk([1.0, 2.0, 3.0])
    assert mean == pytest.approx(2.0)
    assert stderr == pytest.approx(1.0 / np.sqrt(3.0))


def test_empirical_risk_single_loss():
    assert empirical_risk([4.0]) == (4.0, 0.0)


def test_empirical_risk_rejects_empty():
    with pytest.raises(ValueError):
        empirical_risk([])
