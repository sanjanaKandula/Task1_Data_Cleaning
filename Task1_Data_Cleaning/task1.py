import pandas as pd

# Load dataset
df = pd.read_csv("dataset.csv")

print("===== ORIGINAL DATA =====")
print(df.head())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
for column in df.columns:
    if df[column].dtype == "object":
        df[column].fillna(df[column].mode()[0], inplace=True)
    else:
        df[column].fillna(df[column].median(), inplace=True)

# Remove extra spaces from text columns
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Convert email to lowercase if Email column exists
if "Email" in df.columns:
    df["Email"] = df["Email"].str.lower()

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\n===== CLEANING COMPLETED =====")
print("Cleaned file saved as cleaned_dataset.csv")
print("Final Shape:", df.shape)