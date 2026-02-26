from src.extract import extract_data
from src.transform import transform_data
from src.analytics.abc import calculate_abc_classification

file_path = "data/raw_inventory.csv"

df = extract_data(file_path)
df = transform_data(df)

abc_results = calculate_abc_classification(df)

print(abc_results["abc_class"].value_counts())