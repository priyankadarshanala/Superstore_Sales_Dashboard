import pandas as pd

# 1. Load dataset (fix encoding issue)
df = pd.read_csv("Superstore.csv", encoding="latin1")

print("✅ Dataset Loaded Successfully")
print(df.head())
print(df.info())

# 2. Remove duplicates
df = df.drop_duplicates()

# 3. Drop rows with missing essential values
df = df.dropna(subset=["Order ID", "Order Date", "Sales", "Profit"])

# 4. Fill missing categorical values with "Unknown"
categorical_cols = ["Customer Name", "Segment", "Country", "City", "State", 
                    "Region", "Category", "Sub-Category"]
for col in categorical_cols:
    if col in df.columns:
        df[col] = df[col].fillna("Unknown")

# 5. Convert Order Date & Ship Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

# Drop rows where dates failed to convert
df = df.dropna(subset=["Order Date", "Ship Date"])

# 6. Create Year, Month, and Month-Year columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month-Year"] = df["Order Date"].dt.to_period("M").astype(str)

# 7. Ensure numeric columns are clean
numeric_cols = ["Sales", "Quantity", "Discount", "Profit"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=numeric_cols)

# Optional: Remove negative/invalid sales values
df = df[df["Sales"] >= 0]

# 8. Preview cleaned data
print("\n✅ Cleaned Data Sample:")
print(df[["Order Date", "Month-Year", "Region", "Category", "Sales", "Profit"]].head())

# 9. Save cleaned dataset
df.to_csv("Superstore_Sales_Cleaned.csv", index=False)
print("\n✅ Cleaned dataset saved as Superstore_Sales_Cleaned.csv")
