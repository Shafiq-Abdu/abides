import pandas as pd

# Define the CSV file path
csv_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\EXCHANGE_AGENT.csv'

# Read the CSV file into a DataFrame
df = pd.read_csv(csv_file_path)

# Define the Parquet file path
parquet_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\EXCHANGE_AGENT.parquet'

# Write the DataFrame to a Parquet file
df.to_parquet(parquet_file_path)

print(f"Parquet file created: {parquet_file_path}")
