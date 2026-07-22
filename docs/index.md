# cardiopy Documentation

## Welcome

The `cardiopy` package provides a curated collection of cardiovascular, clinical, 
and epidemiological datasets for data analysis, statistical modeling, and machine learning 
research in cardiology. It includes datasets related to **cardiac arrest risk factors, 
heart disease prediction, Framingham 10-year coronary risk, hospital care quality metrics, 
electrocardiogram (ECG) time-series signals, and international cardiovascular cohorts 
from India, Bangladesh, and Iraq**.

The package contains clinical parameters, laboratory biomarkers (such as CK-MB and troponin), 
demographic profiles, and 1D-ECG signals sampled for regression, classification, 
and predictive analytics in cardiovascular medicine.


### Philosophy

The author's vision is to create **specialized dataset packages** focused on specific 
themes and topics. Instead of searching through multiple generic data packages or unverified 
repositories to find relevant datasets, users can go directly to a thematic package where 
all datasets are carefully curated around a particular subject.

In the case of `cardiopy`, every dataset is **exclusively focused on cardiology, 
cardiovascular risk assessment, clinical heart failure records, and cardiac diagnostics**, 
making it the go-to resource for researchers, data scientists, statisticians, cardiologists, 
epidemiologists, educators, and students working in the fields of cardiovascular medicine, 
biostatistics, and healthcare machine learning.


## Getting Started

### Installation

#### From PyPI (Recommended)

The easiest way to install `cardiopy` is directly from PyPI:

```bash
pip install cardiopy
```

#### From GitHub (Latest Development Version)

To get the latest development version with the newest features and bug fixes:

```bash
pip install git+https://github.com/yuyoun25/cardiopy
```

### Quick Start Tutorial

#### 1. Import the Package

```python
import cardiopy as cdp
```

#### 2. List Available Datasets

See all datasets included in the package:

```python
# Get list of all datasets
datasets = cdp.list_datasets()
print(datasets)
```

#### 3. Load a Dataset

Load any dataset as a pandas DataFrame:

```python
# Load heart_patients
df = cdp.load_dataset('heart_patients')

# Display first rows
print(df.head())

# Check dataset dimensions
print(f"Shape: {df.shape}")
```

#### 4. Describe a dataset

```python
# Describe a dataset
print(cdp.describe("heart_patients"))
```

### Basic Concepts

#### Dataset Naming Convention

All dataset names in `cardiopy` follow a consistent naming pattern:

- Lowercase with underscores: `heart_patients`
- Descriptive names that reflect content


#### Some Datasets available at `cardiopy`

Every dataset is **exclusively focused on cardiology, cardiovascular risk assessment, heart failure clinical records, and related topics for data analysis, statistical modeling, and machine learning**:

| Dataset Name | Description |
| :--- | :--- |
| **cardiac_arrest** | Clinical and demographic data from the UCI repository for cardiac arrest risk evaluation and predictive modeling. |
| **heart_patients** | Contains 1,025 patient records with cardiac health attributes such as age, sex, chest pain type, and resting blood pressure. |
| **heart_healthcare** | Features 76 clinical attributes (14 commonly used) from the Cleveland database for heart disease presence classification. |


> **Disclaimer:** The datasets included in `cardiopy` are provided strictly for 
> educational, research, and informational purposes. 
> For cardiac diagnosis, treatment decisions, or any clinical or healthcare-related 
> decision-making, always consult a qualified cardiologist or healthcare professional.

#### Data Licenses

All datasets included in `cardiopy` are sourced from **Kaggle** and maintain their original open-source licenses (such as **CC0: Public Domain**, **MIT**, **Apache 2.0**, or **CC BY 4.0**).

- The `cardiopy` package itself is distributed under the open-source **MIT License**.