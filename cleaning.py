import pandas as pd

# Load dataset
df = pd.read_csv("superstore.csv/train.csv")
# Check dataset
print(df.head())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df = df.fillna("Unknown")

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Remove extra spaces
df.columns = df.columns.str.strip()

# Save cleaned file
df.to_csv("cleaned_superstore.csv", index=False)

print("Data Cleaned Successfully!")