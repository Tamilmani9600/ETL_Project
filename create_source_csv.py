import pandas as pd
import argparse

def get_topic_data(topic):
    """Return sample data for the given topic."""
    if topic.lower() == 'sales':
        data = {
            'product': ['Apple', 'Banana', 'Apple', 'Orange', 'Banana'],
            'quantity': [10, 5, 2, 0, 3],
            'price': [0.5, 0.3, 0.5, 0.8, 0.3],
            'sale_date': ['2026-01-01', '2026-01-02', '2026-01-03', '2026-01-04', '2026-01-05']
        }
        return pd.DataFrame(data)
    elif topic.lower() == 'inventory':
        data = {
            'product': ['Apple', 'Banana', 'Orange', 'Grape'],
            'stock_level': [100, 50, 75, 200],
            'reorder_level': [20, 10, 15, 50],
            'last_restocked': ['2026-01-01', '2026-01-02', '2026-01-03', '2026-01-04']
        }
        return pd.DataFrame(data)
    elif topic.lower() == 'employees':
        data = {
            'employee_id': [101, 102, 103, 104],
            'name': ['Alice Smith', 'Bob Johnson', 'Carol Williams', 'David Brown'],
            'department': ['Sales', 'Engineering', 'Marketing', 'HR'],
            'salary': [55000, 75000, 60000, 50000]
        }
        return pd.DataFrame(data)
    else:
        raise ValueError(f"Unsupported topic: {topic}. Supported topics: sales, inventory, employees")

def create_source_csv(topic, csv_path=None):
    """Create a CSV file for the given topic."""
    if csv_path is None:
        csv_path = f"{topic}.csv"
    
    df = get_topic_data(topic)
    df.to_csv(csv_path, index=False)
    print(f'Source CSV for topic "{topic}" created at {csv_path}')
    return csv_path

def main():
    parser = argparse.ArgumentParser(description='Create sample CSV files for given topics.')
    parser.add_argument('--topics', default='sales', 
                        help='Comma-separated list of topics (e.g., "sales,inventory,employees")')
    parser.add_argument('--output-dir', default='.', 
                        help='Directory to save CSV files (default: current directory)')
    args = parser.parse_args()

    # Split topics by comma and strip whitespace
    topic_list = [t.strip() for t in args.topics.split(',') if t.strip()]
    
    if not topic_list:
        print("Error: No topics provided")
        return

    created_files = []
    for topic in topic_list:
        try:
            csv_path = create_source_csv(topic, f"{args.output_dir}/{topic}.csv")
            created_files.append(csv_path)
        except ValueError as e:
            print(f"Error creating CSV for topic '{topic}': {e}")
    
    if created_files:
        print(f"\nSuccessfully created {len(created_files)} CSV file(s):")
        for f in created_files:
            print(f"  - {f}")

if __name__ == '__main__':
    main()