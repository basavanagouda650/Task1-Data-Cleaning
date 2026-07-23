import pandas as pd

# Read the dataset
df = pd.read_csv("marketing_campaign.csv", sep="\t")

# Fill missing values
df["Income"] = df["Income"].fillna(df["Income"].median())

# Remove duplicates
df = df.drop_duplicates()

# Convert date column
df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"], dayfirst=True)

# Clean column names
df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("Data cleaning completed successfully!")
print("Cleaned dataset saved as cleaned_dataset.csv")