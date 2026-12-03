"""
Temporal Trend & Trajectory Feature Calculus
============================================
Calculates longitudinal dynamics across historical sequences:
- Linear trend slope (rate of GPA / attendance change over time)
- Acceleration (recent slope vs historical slope)
- Volatility (standard deviation of performance)
- Consecutive deterioration streaks (number of consecutive drops)
- Recent-vs-Baseline Delta (change from initial year to current prediction cutoff)
"""

from typing import List
import numpy as np


def compute_linear_slope(values: List[float]) -> float:
    """Computes ordinary least-squares slope across a sequence of historical values."""
    clean_vals = [v for v in values if v is not None and not np.isnan(v)]
    if len(clean_vals) < 2:
        return 0.0
    x = np.arange(len(clean_vals))
    y = np.array(clean_vals)
    x_mean = np.mean(x)
    y_mean = np.mean(y)
    denom = np.sum((x - x_mean) ** 2)
    if denom == 0:
        return 0.0
    slope = float(np.sum((x - x_mean) * (y - y_mean)) / denom)
    return slope


def compute_consecutive_drops(values: List[float]) -> int:
    """Computes the current streak of consecutive drops in a sequence."""
    clean_vals = [v for v in values if v is not None and not np.isnan(v)]
    if len(clean_vals) < 2:
        return 0
    streak = 0
    for i in range(len(clean_vals) - 1, 0, -1):
        if clean_vals[i] < clean_vals[i - 1]:
            streak += 1
        else:
            break
    return streak


def compute_recent_vs_baseline_delta(values: List[float]) -> float:
    """Computes difference between most recent value and baseline (first) value."""
    clean_vals = [v for v in values if v is not None and not np.isnan(v)]
    if len(clean_vals) < 2:
        return 0.0
    return float(clean_vals[-1] - clean_vals[0])


def compute_volatility(values: List[float]) -> float:
    """Computes sample standard deviation of historical sequence."""
    clean_vals = [v for v in values if v is not None and not np.isnan(v)]
    if len(clean_vals) < 2:
        return 0.0
    return float(np.std(clean_vals, ddof=1))
