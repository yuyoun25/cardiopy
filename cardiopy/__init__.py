"""
cardiopy
A Python package providing a curated collection of cardiovascular, cardiac, electrocardiogram (ECG), and heart disease datasets in CSV format from Kaggle sources.
"""

__version__ = "0.1.0"

from .core import load_dataset, list_datasets, describe
from .datasets import DATASETS

__all__ = [
    "load_dataset",
    "list_datasets",
    "describe",
    "DATASETS",
    "__version__",
]
