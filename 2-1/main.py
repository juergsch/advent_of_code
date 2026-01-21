# Advent of code 2025 2-1
from pathlib import Path
from logic import load_data, create_product_ids, get_invalid_product_ids


test_mode = True
data_file = Path("data.txt") if test_mode else Path("data.txt")

data_stream = load_data(data_file)
product_ids = create_product_ids(data_stream)
invalid_product_ids = get_invalid_product_ids(product_ids)

# add invalid product IDs
print(f"Solution = {sum(invalid_product_ids)}")