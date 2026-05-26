import pandas as pd
import argparse

def extract(source_csv):
    """Extract data from source CSV file."""
    df = pd.read_csv(source_csv)
    return df

def transform(df):
    """Transform data: filter out zero/negative quantity, add total_sales."""
    # Filter out rows where quantity <= 0
    df = df[df['quantity'] > 0].copy()
    # Calculate total sales
    df['total_sales'] = df['quantity'] * df['price']
    return df

def load(df, target_csv):
    """Load data into target CSV file."""
    df.to_csv(target_csv, index=False)

def main():
    parser = argparse.ArgumentParser(description='ETL process for sales data (CSV files).')
    parser.add_argument('--source', default='source.csv', help='Source CSV file')
    parser.add_argument('--target', default='target.csv', help='Target CSV file')
    args = parser.parse_args()

    print(f'Extracting from {args.source}...')
    df = extract(args.source)
    print(f'Extracted {len(df)} rows.')

    print('Transforming...')
    df_transformed = transform(df)
    print(f'After transformation: {len(df_transformed)} rows.')

    print(f'Loading into {args.target}...')
    load(df_transformed, args.target)
    print('Load complete.')

if __name__ == '__main__':
    main()