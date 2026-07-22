# cardiopy – Examples

This page provides practical examples of using `cardiopy` for cardiovascular data analysis, predictive modeling, and exploration.

## Basic Examples

### Example 1: Loading and Exploring a Dataset

Learn how to load a dataset and perform basic exploration using `cardiopy` and `pandas`.

```python
import cardiopy as cdp

# Load the Framingham Heart Study dataset for 10-year coronary heart disease risk
framingham_df = cdp.load_dataset("framingham_heart_study")

# Display first few rows
print(framingham_df.head())

# Check dataset shape
print(f"\nDataset shape: {framingham_df.shape}")

# View column names
print(f"\nColumns: {list(framingham_df.columns)}")

# Get summary statistics
print("\nSummary statistics:")
print(framingham_df.describe())

# Check for missing values
print("\nMissing values:")
print(framingham_df.isnull().sum())

```