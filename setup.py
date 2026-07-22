from setuptools import setup, find_packages
import os

# Read the contents of README.md
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="cardiopy",
    version="0.1.0",
    author="Yuna Youn Ipanaque",
    author_email="yuna.youn@alum.udep.edu.pe",
    description=(
        "A curated collection of cardiovascular, clinical trial, and heart disease datasets for "
        "data analysis, statistical modeling, and machine learning research. "
        "Includes cardiac arrest risk evaluations, UCI Cleveland heart disease database subsets, "
        "Framingham 10-year coronary risk factors, 1D ECG time-series signals for regression, "
        "cardiac biomarkers (CK-MB, troponin), hospital performance metrics, and regional risk assessments "
        "from Kaggle sources."
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yuyoun25/cardiopy",
    project_urls={
        "Bug Tracker": "https://github.com/yuyoun25/cardiopy/issues",
        "Documentation": "https://github.com/yuyoun25/cardiopy",
        "Source Code": "https://github.com/yuyoun25/cardiopy",
    },
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "cardiopy": [
            "data/*.csv",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",

        # Audience
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Healthcare Industry",

        # License
        "License :: OSI Approved :: MIT License",

        # Topics
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Scientific/Engineering :: Bio-Informatics",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
        "Topic :: Software Development :: Libraries :: Python Modules",

        # Python Versions
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",

        # OS
        "Operating System :: OS Independent",

        # Language
        "Natural Language :: English",
    ],
    keywords=[
    "cardiology", "cardiovascular", "heart disease", "cardiac arrest", "coronary heart disease",
    "troponin", "ck-mb", "ecg", "time series", "electrocardiogram", "clinical data",
    "risk assessment", "predictive modeling", "survival analysis", "epidemiology", 
    "biostatistics", "medical statistics", "data science", "machine learning",
    "datasets", "open data", "open science", "research", "healthcare", "kaggle",
],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.5,<3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "docs": [
            "mkdocs",
            "mkdocs-material",
        ],
    },
    license="MIT",
    zip_safe=False,
)