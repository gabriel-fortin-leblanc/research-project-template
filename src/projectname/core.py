"""Core objects of the project.

This module is a placeholder that shows the conventions: numpy
docstrings, no global state, randomness passed in explicitly.
Replace it with the project's own code.
"""

import numpy as np


def make_rng(seed, *keys):
    """Build a random generator from a seed and identifying keys.

    The same ``(seed, *keys)`` always gives the same stream, so two
    runs that share a seed are paired replication by replication.

    Parameters
    ----------
    seed : int
        Base entropy of the experiment.
    *keys : int
        Integers identifying the stream, such as a replication
        index.

    Returns
    -------
    numpy.random.Generator
        The generator.
    """
    return np.random.default_rng([seed, *keys])


def empirical_risk(losses):
    """Mean of a sample of losses and its standard error.

    Parameters
    ----------
    losses : array_like
        One-dimensional sample of losses.

    Returns
    -------
    mean : float
        Sample mean.
    stderr : float
        Standard error of the mean (zero for a single loss).
    """
    losses = np.asarray(losses, dtype=float)
    if losses.ndim != 1 or losses.size == 0:
        raise ValueError("losses must be a non-empty 1-D array")
    mean = float(losses.mean())
    if losses.size == 1:
        return mean, 0.0
    stderr = float(losses.std(ddof=1) / np.sqrt(losses.size))
    return mean, stderr
