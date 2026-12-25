import warnings

import numpy as np
import pytest

from arrays import zscore_rows


def test_zscore_rows_normal():
    """Standardises normal rows to mean 0 and population std 1."""
    x = np.array([[2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0], [10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0]])
    z = zscore_rows(x)

    assert z.shape == x.shape
    assert z.mean(axis=1) == pytest.approx([0.0, 0.0])
    assert z.std(axis=1) == pytest.approx([1.0, 1.0])
    assert z[0] == pytest.approx([-1.5, -0.5, -0.5, -0.5, 0.0, 0.0, 1.0, 2.0])


def test_zscore_rows_non_square():
    """Works along rows (axis=1) on a non-square matrix without axis confusion."""
    x = np.array(
        [
            [1, 2, 3, 4, 5],
            [10, 20, 30, 40, 50],
            [0, 0, 10, 20, 20],
        ]
    )
    z = zscore_rows(x)

    assert z.shape == (3, 5)
    assert np.issubdtype(z.dtype, np.floating)
    assert z.mean(axis=1) == pytest.approx([0.0, 0.0, 0.0])
    assert z.std(axis=1) == pytest.approx([1.0, 1.0, 1.0])


def test_zscore_rows_zero_variance():
    """Zero-variance rows return 0.0 without NaN, Inf, or RuntimeWarning."""
    x = np.array(
        [
            [7.0, 7.0, 7.0, 7.0],
            [0.0, 0.0, 0.0, 0.0],
            [2.0, 4.0, 6.0, 8.0],
        ]
    )
    with warnings.catch_warnings():
        warnings.simplefilter("error", RuntimeWarning)
        z = zscore_rows(x)

    assert z[0].tolist() == [0.0, 0.0, 0.0, 0.0]
    assert z[1].tolist() == [0.0, 0.0, 0.0, 0.0]
    assert not np.isnan(z).any()
    assert not np.isinf(z).any()
    assert z[2] == pytest.approx([-1.34164079, -0.4472136, 0.4472136, 1.34164079])