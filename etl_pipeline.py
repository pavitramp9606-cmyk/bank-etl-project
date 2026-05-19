import pandas as pd

# -----------------------------
# EXTRACT
# -----------------------------

print("Reading raw transaction data...")

df = pd.read_csv("transactions_raw.csv")

print(df)

# -----------------------------
# TRANSFORM
# -----------------------------

print("\nRemoving failed transactions...")

df = df[df["status"] == "success"]

print(df)

# Handle NULL amounts
print("\nHandling NULL values...")

df["amount"] = df["amount"].fillna(0)

# Create transaction category
print("\nCreating transaction type column...")

df["txn_type"] = df["amount"].apply(
    lambda x: "HIGH_VALUE" if x >= 10000 else "NORMAL"
)

# Keep only required columns
df_final = df[
    [
        "txn_id",
        "customer_id",
        "amount",
        "txn_date",
        "txn_type"
    ]
]

print("\nFinal transformed data:")

print(df_final)

# -----------------------------
# LOAD
# -----------------------------

print("\nSaving cleaned data...")

df_final.to_csv(
    "transactions_cleaned.csv",
    index=False
)

print("\nETL Pipeline completed successfully!")