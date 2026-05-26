🚀 ETL Project — CSV Data Pipeline with Automated Testing

Welcome to the ETL Project — a simple yet powerful example of an Extract → Transform → Load workflow using Python and CSV files.

This project demonstrates:

📥 Extracting data from CSV files
🔄 Transforming and cleaning datasets
📤 Loading processed data into new CSV files
✅ Automated testing with Pytest
📂 Project Structure
etl_project/
│
├── create_source_csv.py   # Generate sample CSV datasets
├── etl_file.py            # Main ETL pipeline
├── test_etl_file.py       # Automated test suite
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
📊 Sample Datasets

Generated using create_source_csv.py

File	Description
sales.csv	Product sales transactions
inventory.csv	Inventory stock information
employees.csv	Employee and salary records
⚡ Quick Start
1️⃣ Install Dependencies
pip install -r requirements.txt

Dependencies include:

pandas
pytest
🏗️ Generate Sample CSV Files

Use the generator script to create datasets for different topics.

Basic Syntax
python create_source_csv.py --topics <topic1,topic2,...>
📌 Examples
Generate only sales data
python create_source_csv.py --topics sales
Generate multiple datasets
python create_source_csv.py --topics sales,inventory,employees
Save files to a custom directory
python create_source_csv.py --topics inventory --output-dir ./data
📚 Supported Topics
Topic	Description
sales	Product sales with quantities, prices, and dates
inventory	Stock levels and reorder thresholds
employees	Employee records with departments and salaries
🔄 Run the ETL Pipeline

The ETL process performs:

Extract → Reads data from a source CSV
Transform → Cleans and enriches data
Load → Writes transformed data into a new CSV
Basic Command
python etl_file.py --source <source_file.csv> --target <target_file.csv>
📌 Examples
Process sales data
python etl_file.py --source sales.csv --target sales_clean.csv
Process inventory data
python etl_file.py --source inventory.csv --target inventory_clean.csv
⚙️ Default Values

If arguments are omitted:

Argument	Default
--source	source.csv
--target	target.csv
🧹 Transformation Rules

For the sales.csv dataset:

✅ Removes rows where:

quantity <= 0

✅ Adds a new calculated column:

total_sales = quantity * price
📈 Example Workflow
Input (sales.csv)
product	quantity	price
Apple	5	10
Banana	0	7
Orange	3	12
Output (sales_clean.csv)
product	quantity	price	total_sales
Apple	5	10	50
Orange	3	12	36
🧪 Run Automated Tests

Verify the ETL pipeline using Pytest.

Command
python -m pytest test_etl_file.py -v
✅ Test Coverage
Test	Purpose
test_extract	Ensures CSV data is read correctly
test_transform	Validates filtering and transformations
test_load	Confirms output is written correctly
📦 Expected Results

After running the ETL process on sales.csv:

Metric	Result
Input rows	5
Output rows	4
Removed rows	1 (quantity = 0)
Added column	total_sales
🛠️ Troubleshooting
❌ ModuleNotFoundError

Install dependencies again:

pip install -r requirements.txt
❌ Unsupported Topic

The script will automatically display all supported topics.

❌ File Not Found

Make sure you're inside the project directory:

cd etl_project
💡 Project Notes
Designed for learning and demonstration purposes
Uses relative file paths
Test fixtures create temporary files safely
Easy to extend with new transformations and datasets
🌟 Suggested Improvements

You can enhance this project by adding:

SQLite or PostgreSQL support
Logging with Python logging
Data validation rules
Airflow orchestration
Docker support
CI/CD with GitHub Actions
🧠 Learning Goals

By working on this project, you'll practice:

Python scripting
CSV processing with Pandas
Data cleaning techniques
Unit testing with Pytest
ETL pipeline design
📬 Need Help?

Check:

test_etl_file.py

to understand expected behavior and transformation logic.

🎉 Happy Data Engineering!

Build → Transform → Test → Repeat 🚀
