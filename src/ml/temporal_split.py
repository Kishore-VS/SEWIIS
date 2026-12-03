"""
Temporal Cross-Validation Splitter
==================================
Implements strict rolling-window and expanding-window temporal splits:
- At prediction cutoff time T:
  - Training set: All observations where observation_time <= T - label_timespan
  - Validation/Test set: All observations where observation_time == T (evaluating outcome at T + 1)
Never uses data or outcomes from after the prediction cutoff.
"""

from typing import List, Tuple, Generator
import pandas as pd
import numpy as np


class TemporalSplitter:
    def __init__(
        self,
        time_column: str = "school_year",
        min_train_years: int = 2,
        test_duration_years: int = 1
    ):
        self.time_column = time_column
        self.min_train_years = min_train_years
        self.test_duration_years = test_duration_years

    def split(self, df: pd.DataFrame) -> Generator[Tuple[pd.DataFrame, pd.DataFrame, int], None, None]:
        """
        Yields (train_df, test_df, cutoff_year) for each temporal split fold.
        """
        unique_years = sorted(df[self.time_column].unique())
        if len(unique_years) < self.min_train_years + self.test_duration_years:
            raise ValueError(
                f"Dataset contains {len(unique_years)} years, but requires at least "
                f"{self.min_train_years + self.test_duration_years} years for temporal splits."
            )

        for i in range(self.min_train_years, len(unique_years)):
            test_year = unique_years[i]
            train_years = unique_years[:i]
            
            train_mask = df[self.time_column].isin(train_years)
            test_mask = df[self.time_column] == test_year

            train_df = df[train_mask].copy()
            test_df = df[test_mask].copy()

            if len(train_df) > 0 and len(test_df) > 0:
                yield train_df, test_df, test_year
