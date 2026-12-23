"""Step 2: read the CSV files, convert one of them to JSON and XML, read the results back."""
import pandas as pd

# 1. Read both CSV files and print their contents
production = pd.read_csv("production.csv")
sales = pd.read_csv("sales.csv")

print("===== production.csv =====")
print(production.to_string())
print("===== sales.csv =====")
print(sales.to_string())

# 2. Convert sales.csv into JSON and XML
sales.to_json("sales.json", orient="records", indent=2)
sales.to_xml("sales.xml", index=False, root_name="sales", row_name="sale")

# 3. Read the JSON and XML files and print their contents
print("===== sales.json =====")
print(pd.read_json("sales.json").to_string())
print("===== sales.xml =====")
print(pd.read_xml("sales.xml").to_string())
