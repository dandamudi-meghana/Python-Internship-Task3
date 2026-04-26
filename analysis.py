import pandas as pd
import matplotlib.pyplot as plt

# Load CSV safely
try:
    df = pd.read_csv("data.csv")
    print("df")
except Exception as e:
    print("Error loading CSV:", e)
    exit()

# Quick overview
print("=== Dataset Info ===")
print(df.info())

print("\n=== First 5 Rows ===")
print(df.head())

# Drop duplicates
df = df.drop_duplicates()

# Fill missing values safely
# Numeric columns
for col in df.select_dtypes(include=['float64', 'int64']).columns:
    df[col] = df[col].fillna(df[col].mean())

# Categorical columns
for col in df.select_dtypes(include=['object']).columns:
    if not df[col].mode().empty:
        df[col] = df[col].fillna(df[col].mode()[0])

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Filter rows (example: age > 30)
if 'age' in df.columns:
    print("\n=== Filtered Rows (age > 30) ===")
    print(df[df['age'] > 30])

# Create new column (income per capita)
if 'income' in df.columns and 'household_size' in df.columns:
    df['income_per_capita'] = df['income'] / df['household_size']

# Group by category and calculate average sales
grouped = None
if 'category' in df.columns and 'sales' in df.columns:
    grouped = df.groupby('category')['sales'].mean().reset_index()
    print("\n=== Average Sales by Category ===")
    print(grouped)

# Summary statistics
print("\n=== Summary Statistics ===")
print(df.describe())

# Value counts
if 'category' in df.columns:
    print("\n=== Category Counts ===")
    print(df['category'].value_counts())

# Graphs
# Age histogram
if 'age' in df.columns:
    df['age'].dropna().hist(bins=5)
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.show()

# Bar chart
if grouped is not None:
    grouped.plot(kind='bar', x='category', y='sales', legend=False)
    plt.title("Average Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Sales")
    plt.show()