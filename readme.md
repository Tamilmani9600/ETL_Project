# 🚀 ETL Project — CSV Data Pipeline with Automated Testing

A simple ETL (Extract, Transform, Load) project built with Python, Pandas, and Pytest. This project demonstrates how raw CSV data can be processed, cleaned, and validated through an automated workflow.

The goal is to provide a beginner-friendly introduction to ETL concepts while following practices commonly used in real-world data engineering projects.

---

## Overview

This project reads data from CSV files, applies basic transformations, and writes the cleaned results to a new CSV file. Automated tests are included to verify that each stage of the pipeline behaves as expected.

### Features

* Extract data from CSV files
* Transform and clean datasets
* Export processed data to new CSV files
* Automated testing with Pytest
* Command-line execution support
* Sample dataset generation
* Modular and easy-to-extend design

---

## Project Structure

```text
etl_project/
│
├── create_source_csv.py   # Generate sample CSV datasets
├── etl_file.py            # ETL pipeline implementation
├── test_etl_file.py       # Automated tests
├── requirements.txt       # Project dependencies
└── README.md              # Documentation
```

---

## Sample Datasets

Generate sample datasets using:

```bash
python create_source_csv.py
```

The script can create the following datasets:

| Dataset       | Description                         |
| ------------- | ----------------------------------- |
| sales.csv     | Product sales transactions          |
| inventory.csv | Inventory and stock information     |
| employees.csv | Employee records and salary details |

---

## Getting Started

### Clone the Repository

```bash
git clone <your-repository-url>
cd etl_project
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

Required packages:

* pandas
* pytest

---

## Generate Sample Data

The dataset generator creates CSV files that can be used for ETL practice and testing.

### Generate a Sales Dataset

```bash
python create_source_csv.py --topics sales
```

### Generate Multiple Datasets

```bash
python create_source_csv.py --topics sales,inventory,employees
```

### Save to a Custom Directory

```bash
python create_source_csv.py --topics inventory --output-dir ./data
```

---

## Supported Dataset Types

| Topic     | Description                                                   |
| --------- | ------------------------------------------------------------- |
| sales     | Product sales including quantity, price, and transaction date |
| inventory | Stock levels and reorder information                          |
| employees | Employee details, departments, and salaries                   |

---

## Running the ETL Pipeline

The pipeline follows the standard ETL process:

```text
Extract → Transform → Load
```

### Pipeline Stages

| Stage     | Description                             |
| --------- | --------------------------------------- |
| Extract   | Read source CSV data                    |
| Transform | Clean and process records               |
| Load      | Write transformed data to a target file |

### Basic Usage

```bash
python etl_file.py --source <source_file.csv> --target <target_file.csv>
```

### Examples

Process sales data:

```bash
python etl_file.py --source sales.csv --target sales_clean.csv
```

Process inventory data:

```bash
python etl_file.py --source inventory.csv --target inventory_clean.csv
```

---

## Default Arguments

If no command-line arguments are provided, the following defaults are used:

| Argument | Default Value |
| -------- | ------------- |
| --source | source.csv    |
| --target | target.csv    |

---

## Transformation Logic

For the `sales.csv` dataset, the pipeline performs the following transformations:

### Remove Invalid Records

Rows with a quantity less than or equal to zero are removed.

```python
quantity <= 0
```

### Add a Derived Column

A new column named `total_sales` is created.

```python
total_sales = quantity * price
```

---

## Example

### Input (`sales.csv`)

| product | quantity | price |
| ------- | -------- | ----- |
| Apple   | 5        | 10    |
| Banana  | 0        | 7     |
| Orange  | 3        | 12    |

### Output (`sales_clean.csv`)

| product | quantity | price | total_sales |
| ------- | -------- | ----- | ----------- |
| Apple   | 5        | 10    | 50          |
| Orange  | 3        | 12    | 36          |

---

## Running Tests

Execute the automated test suite with:

```bash
python -m pytest test_etl_file.py -v
```

### Test Coverage

| Test           | Purpose                                      |
| -------------- | -------------------------------------------- |
| test_extract   | Verify CSV files are read correctly          |
| test_transform | Validate transformation rules                |
| test_load      | Ensure output files are written successfully |

---

## Expected Results

After processing the sample `sales.csv` dataset:

| Metric       | Value       |
| ------------ | ----------- |
| Input rows   | 5           |
| Output rows  | 4           |
| Removed rows | 1           |
| Added column | total_sales |

---

## Troubleshooting

### ModuleNotFoundError

Reinstall the project dependencies:

```bash
pip install -r requirements.txt
```

### Unsupported Topic

Use one of the supported dataset types listed above.

### File Not Found

Make sure you are running commands from the project directory:

```bash
cd etl_project
```

---

## Why This Project?

This project is designed to help you practice:

* Python scripting
* Data processing with Pandas
* Data cleaning techniques
* Automated testing with Pytest
* ETL pipeline development
* Writing maintainable and modular code

It also serves as a good foundation for more advanced data engineering projects.

---

## Possible Enhancements

Some ideas for extending the project:

* SQLite or PostgreSQL integration
* Logging with Python's `logging` module
* Data validation and schema checks
* Apache Airflow orchestration
* Docker support
* CI/CD using GitHub Actions
* Cloud storage integration
* Reporting dashboards

---

## ETL Workflow

```text
CSV Source
    │
    ▼
Extract Data
    │
    ▼
Transform & Clean
    │
    ▼
Load Processed Data
    │
    ▼
Validate with Tests
```

---

## Additional Notes

If you'd like to understand the expected behavior of the pipeline, review the test suite in:

```bash
test_etl_file.py
```

The tests provide examples of the transformations performed and help document the intended functionality.

---

## Contributing

Contributions, improvements, and suggestions are welcome. Feel free to open an issue or submit a pull request.

---

## License

This project is available for educational and learning purposes. Add a license file if you plan to distribute it publicly.

---

Happy coding and enjoy building data pipelines! 🚀
