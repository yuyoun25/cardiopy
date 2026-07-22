# cardiopy

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

The `cardiopy` package provides a curated collection of cardiovascular, clinical trial, and heart disease datasets for data analysis, statistical modeling, and machine learning research. Includes cardiac arrest risk evaluations, UCI Cleveland heart disease database subsets, Framingham 10-year coronary risk factors, 1D ECG time-series signals for regression, cardiac biomarkers (CK-MB, troponin), hospital performance metrics, and regional risk assessments from Kaggle sources.


## Installation
You can install the `cardiopy` package from PyPI:
```bash
pip install cardiopy
```

## Usage
```python

import cardiopy as cdp

# List all available datasets

datasets = cdp.list_datasets()
print(datasets)

# Load a specific dataset

df = cdp.load_dataset('cardiac_arrest')
print(df.head())

# Describe dataset

df_01 = cdp.describe('cardiac_arrest')
print(df_01)

```

## Some Available Datasets

| Dataset | Description |
|---------|-------------|
| `cardiac_arrest` | Clinical and demographic data from the UCI repository for cardiac arrest risk evaluation and predictive modeling. |
| `heart_patients` | Contains 1,025 patient records with cardiac health attributes such as age, sex, chest pain type, and resting blood pressure. |
| `heart_healthcare` | Features 76 clinical attributes (14 commonly used) from the Cleveland database for heart disease presence classification. |


> Run `cardiopy.list_datasets()` or `cdp.list_datasets()` (using `cdp` as alias) to see the full list of available datasets.

## Disclaimer

The datasets included in `cardiopy` are provided strictly for educational,
research, and informational purposes. All datasets originate from open Kaggle sources
and retain their original licenses and attributions.

The author of `cardiopy` makes no warranties, express or implied, regarding
the accuracy, completeness, or suitability of any dataset for a particular purpose.
Users are solely responsible for ensuring that their use of these datasets complies
with applicable laws, regulations, and ethical guidelines.

Any findings, conclusions, or decisions derived from the use of these datasets
are the sole responsibility of the user. The author shall not be held liable for
any direct, indirect, incidental, or consequential damages arising from the use
or misuse of the datasets included in this library.

For clinical, diagnostic, or any medical decision-making purposes, always consult
a qualified healthcare professional or cardiologist.


## License

The `cardiopy` library is released under the **MIT License**, which allows for open use, modification, and distribution.
See the [LICENSE](LICENSE) file for details.