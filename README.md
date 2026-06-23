# Data Quality Checker CLI

A command-line tool that scans CSV/JSON datasets and reports data quality issues.

## Features
- Null value detection
- Duplicate row finder
- Outlier detection (IQR method)
- Type mismatch checker
- Quality score out of 100
- Export report as HTML or CSV

## Tech Stack
Python, Pandas

## Installation
pip install -r requirements.txt

## Usage
python main.py datasets/sample.csv
python main.py datasets/sample.csv --export html