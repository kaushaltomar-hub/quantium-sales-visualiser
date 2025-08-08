import pandas as pd
import glob
import os

# Path to your raw sales files
input_path = "data/daily_sales_data_*.csv"
output_path = "data/cleaned_sales_data.csv"

# Read all matching CSV files
all_files = glob.glob(input_path)

# List to store each file's data
dataframes = []

for file in all_files:
    df = pd.read_csv(file)
    
    # Example cleaning:
    # 1. Remove rows with missing values
    df.dropna(inplace=True)
    
    # 2. Ensure date is a datetime
    df["date"] = pd.to_datetime(df["date"])
    
    # 3. Remove $ and convert price to float
    df["price"] = df["price"].replace('[\$,]', '', regex=True).astype(float)
    
    # 4. Filter only "pink morsel" products (if needed)
    df = df[df["product"] == "pink morsel"]
    
    dataframes.append(df)

# Combine all data
merged_df = pd.concat(dataframes, ignore_index=True)

# Save cleaned file
os.makedirs("data", exist_ok=True)
merged_df.to_csv(output_path, index=False)

print(f"✅ Cleaned file saved: {output_path}")
