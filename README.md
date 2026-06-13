# Data Cleaning & Structural Validation

## Project Overview

This project focuses on transforming raw and unstructured data into a clean, consistent, and analysis-ready format. The dataset contains duplicate records, missing values, and inconsistent formatting, which are addressed through a data cleaning pipeline implemented in Python using Pandas.

## Objective

* Remove duplicate records
* Handle missing values
* Standardize data formats
* Improve data quality and consistency
* Generate a cleaned dataset for further analysis

## Technologies Used

* Python 3.10
* Pandas

## Project Structure

Task1_Data_Cleaning/

├── dataset.csv

├── task1.py

├── cleaned_dataset.csv

└── README.md

## Features

* Duplicate record removal
* Missing value handling using median and mode
* Text field cleaning and formatting
* Email standardization
* Generation of a cleaned output dataset

## How to Run

### Install Dependencies

```bash
pip install pandas
```

### Execute the Script

```bash
python task1.py
```

## Output

After execution, a new file named `cleaned_dataset.csv` will be generated containing the cleaned and validated data.

## Sample Dataset

```csv
ID,Name,Age,Email
1,John,25,john@gmail.com
2,Mary,,MARY@GMAIL.COM
3,John,25,john@gmail.com
4,Ravi,30,
```

## Results

* Missing values handled successfully
* Duplicate records removed
* Dataset cleaned and standardized
* Output file generated for analysis

## Author

Kandula Sanjana
