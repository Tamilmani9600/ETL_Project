import os
import tempfile
import pandas as pd
import pytest
from etl_file import extract, transform, load

@pytest.fixture
def source_csv():
    """Create a temporary source CSV file with known data."""
    fd, path = tempfile.mkstemp(suffix='.csv')
    os.close(fd)
    df = pd.DataFrame({
        'product': ['Apple', 'Banana', 'Apple', 'Orange', 'Banana'],
        'quantity': [10, 5, 2, 0, 3],
        'price': [0.5, 0.3, 0.5, 0.8, 0.3],
        'sale_date': ['2026-01-01', '2026-01-02', '2026-01-03', '2026-01-04', '2026-01-05']
    })
    df.to_csv(path, index=False)
    yield path
    os.unlink(path)

def test_extract(source_csv):
    df = extract(source_csv)
    assert len(df) == 5
    assert list(df.columns) == ['product', 'quantity', 'price', 'sale_date']

def test_transform(source_csv):
    df = extract(source_csv)
    df_transformed = transform(df)
    # Should have 4 rows (removed the one with quantity 0)
    assert len(df_transformed) == 4
    assert 'total_sales' in df_transformed.columns
    # Check total_sales calculation
    expected_totals = [10*0.5, 5*0.3, 2*0.5, 3*0.3]  # Apple, Banana, Apple, Banana
    actual_totals = df_transformed['total_sales'].tolist()
    assert actual_totals == expected_totals

def test_load(source_csv):
    df = extract(source_csv)
    df_transformed = transform(df)
    fd, target_path = tempfile.mkstemp(suffix='.csv')
    os.close(fd)
    try:
        load(df_transformed, target_path)
        # Verify loaded data
        df_loaded = pd.read_csv(target_path)
        assert len(df_loaded) == 4
        assert list(df_loaded.columns) == ['product', 'quantity', 'price', 'sale_date', 'total_sales']
        # Check that total_sales matches
        pd.testing.assert_series_equal(
            df_loaded['total_sales'],
            df_transformed['total_sales'].reset_index(drop=True),
            check_names=False
        )
    finally:
        os.unlink(target_path)

if __name__ == '__main__':
    pytest.main([__file__, '-v'])