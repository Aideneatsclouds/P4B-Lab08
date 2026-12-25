"""Week 9 - NumPy for a genes x samples count matrix."""
import numpy as np


def cpm(counts: np.ndarray) -> np.ndarray:
    """Counts per million, computed per sample (column)."""
    arr = np.asarray(counts, dtype=float)
    col_sums = arr.sum(axis=0)
    if np.any(col_sums == 0):
        raise ValueError("Sample total counts cannot be zero.")
    return (arr / col_sums) * 1_000_000


def log2p(x: np.ndarray, pseudocount: float = 1.0) -> np.ndarray:
    """log2(x + pseudocount); the pseudocount avoids log2(0)."""
    if pseudocount <= 0:
        raise ValueError("pseudocount must be positive.")
    arr = np.asarray(x, dtype=float)
    if np.any(arr < 0):
        raise ValueError("Input array x cannot contain negative values.")
    return np.log2(arr + pseudocount)


def zscore_rows(x: np.ndarray) -> np.ndarray:
    """Standardise each row (gene) to mean 0 and standard deviation 1.

    Uses the population standard deviation. Rows with zero variance become 0.0.
    """
    raise NotImplementedError("TODO: implement zscore_rows")


def top_variable(x: np.ndarray, n: int) -> np.ndarray:
    """Indices of the n rows with the highest variance, most variable first."""
    raise NotImplementedError("TODO: implement top_variable")
