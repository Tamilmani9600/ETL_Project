# 🚀 ETL Project — CSV Data Pipeline with Automated Testing

> **Extract → Transform → Load → Test → Automate**
> A beginner-friendly yet production-inspired ETL pipeline built with **Python**, **Pandas**, and **Pytest**.

---

# 🌟 Project Overview

This project demonstrates how a real-world ETL pipeline works using simple CSV datasets.

## 🔥 Features

* 📥 Extract data from CSV files
* 🔄 Clean and transform datasets
* 📤 Load processed data into new CSV files
* ✅ Automated testing using Pytest
* ⚡ Command-line execution support
* 📊 Multiple dataset generators
* 🧪 Easy-to-extend ETL architecture

---

# 📂 Project Structure

```bash
etl_project/
│
├── create_source_csv.py   # Generate sample CSV datasets
├── etl_file.py            # Main ETL pipeline
├── test_etl_file.py       # Automated test suite
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

# 📊 Sample Datasets

Generated using:

```bash
python create_source_csv.py
```

| Dataset         | Description                 |
| --------------- | --------------------------- |
| `sales.csv`     | Product sales transactions  |
| `inventory.csv` | Inventory stock information |
| `employees.csv` | Employee and salary records |

---

# ⚡ Quick Start

## 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd etl_project
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 📦 Required Packages

* pandas
* pytest

---

# 🏗️ Generate Sample CSV Files

The generator script creates realistic datasets for ETL practice.

## ✅ Basic Syntax

```bash
python create_source_csv.py --topics <topic1,topic2,...>
```

---

## 📌 Examples

### 🔹 Generate Sales Dataset

```bash
python create_source_csv.py --topics sales
```

### 🔹 Generate Multiple Datasets

```bash
python create_source_csv.py --topics sales,inventory,employees
```

### 🔹 Save Files to Custom Directory

```bash
python create_source_csv.py --topics inventory --output-dir ./data
```

---

# 📚 Supported Topics

| Topic       | Description                                      |
| ----------- | ------------------------------------------------ |
| `sales`     | Product sales with quantities, prices, and dates |
| `inventory` | Stock levels and reorder thresholds              |
| `employees` | Employee records with departments and salaries   |

---

# 🔄 Run the ETL Pipeline

The ETL pipeline follows 3 simple stages:

```text
Extract → Transform → Load
```

| Stage        | Description               |
| ------------ | ------------------------- |
| 📥 Extract   | Reads source CSV data     |
| 🔄 Transform | Cleans and enriches data  |
| 📤 Load      | Writes transformed output |

---

## ✅ Basic Command

```bash
python etl_file.py --source <source_file.csv> --target <target_file.csv>
```

---

## 📌 Examples

### 🔹 Process Sales Data

```bash
python etl_file.py --source sales.csv --target sales_clean.csv
```

### 🔹 Process Inventory Data

```bash
python etl_file.py --source inventory.csv --target inventory_clean.csv
```

---

# ⚙️ Default Values

If no arguments are provided:

| Argument   | Default      |
| ---------- | ------------ |
| `--source` | `source.csv` |
| `--target` | `target.csv` |

---

# 🧹 Transformation Rules

For the `sales.csv` dataset:

## ✅ Removes Invalid Rows

```python
quantity <= 0
```

---

## ✅ Adds Calculated Column

```python
total_sales = quantity * price
```

---

# 📈 Example Workflow

## 📥 Input — `sales.csv`

| product | quantity | price |
| ------- | -------- | ----- |
| Apple   | 5        | 10    |
| Banana  | 0        | 7     |
| Orange  | 3        | 12    |

---

## 📤 Output — `sales_clean.csv`

| product | quantity | price | total_sales |
| ------- | -------- | ----- | ----------- |
| Apple   | 5        | 10    | 50          |
| Orange  | 3        | 12    | 36          |

---

# 🧪 Run Automated Tests

Validate the ETL workflow using Pytest.

## ✅ Command

```bash
python -m pytest test_etl_file.py -v
```

---

# ✅ Test Coverage

| Test             | Purpose                                 |
| ---------------- | --------------------------------------- |
| `test_extract`   | Ensures CSV data is read correctly      |
| `test_transform` | Validates filtering and transformations |
| `test_load`      | Confirms output is written correctly    |

---

# 📦 Expected Results

After processing `sales.csv`:

| Metric       | Result             |
| ------------ | ------------------ |
| Input rows   | 5                  |
| Output rows  | 4                  |
| Removed rows | 1 (`quantity = 0`) |
| Added column | `total_sales`      |

---

# 🛠️ Troubleshooting

## ❌ ModuleNotFoundError

Reinstall dependencies:

```bash
pip install -r requirements.txt
```

---

## ❌ Unsupported Topic

The script automatically displays all supported topics.

---

## ❌ File Not Found

Ensure you're inside the project directory:

```bash
cd etl_project
```

---

# 💡 Project Highlights

✨ Beginner-friendly ETL workflow
✨ Uses relative file paths
✨ Safe temporary test fixtures
✨ Modular transformation logic
✨ Easy to extend with new datasets

---

# 🌟 Future Enhancements

You can extend this project with:

* 🗄️ SQLite / PostgreSQL integration
* 📜 Logging with Python `logging`
* 🧹 Advanced data validation
* ⏰ Airflow orchestration
* 🐳 Docker support
* 🔁 CI/CD with GitHub Actions
* ☁️ Cloud storage integration
* 📊 Dashboard reporting

---

# 🧠 Learning Goals

By building this project, you'll practice:

* 🐍 Python scripting
* 📊 CSV processing using Pandas
* 🧹 Data cleaning techniques
* 🧪 Unit testing with Pytest
* ⚡ ETL pipeline design
* 🏗️ Modular project structure

---

# 📸 Example End-to-End Flow

```text
CSV Source File
       │
       ▼
📥 Extract Data
       │
       ▼
🔄 Clean & Transform
       │
       ▼
📤 Load Processed CSV
       │
       ▼
✅ Validate with Pytest
```

---

# 📬 Need Help?

Check the test file below to understand the expected behavior:

```bash
test_etl_file.py
```

It contains transformation validations and ETL workflow tests.

---

# 🎉 Happy Data Engineering!

```text
Build → Transform → Test → Repeat 🚀
```

---

## ⭐ If You Like This Project

Give it a ⭐ on GitHub and keep building awesome ETL pipelines!
