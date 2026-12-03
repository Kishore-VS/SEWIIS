"""
Base Dataset Adapter
====================
Defines the standard interface for transforming source datasets
into the canonical educational data format.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Tuple
import pandas as pd


class BaseDatasetAdapter(ABC):
    def __init__(self, dataset_name: str, source_path: str):
        self.dataset_name = dataset_name
        self.source_path = source_path
        self.metadata: Dict[str, Any] = {}

    @abstractmethod
    def load_and_transform(self) -> Tuple[pd.DataFrame, Dict[str, Any]]:
        """
        Loads raw data and transforms it into the canonical schema.
        Returns:
            Tuple[pd.DataFrame, Dict[str, Any]]: Transformed DataFrame and metadata dictionary.
        """
        pass

    def get_provenance_record(self) -> Dict[str, Any]:
        """Returns provenance metadata for tracking data lineage."""
        return {
            "dataset_name": self.dataset_name,
            "source_path": self.source_path,
            **self.metadata
        }
