# simple_sales_dashboard.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Load Dataset Safely
# -------------------------------
try:
    df = pd.read_csv("sales.csv")
except FileNotFoundError:
    print("Error: The file 'sales.csv' was not found.")
    exit()

# Ensure required columns exist
required_cols = ['Total Revenue', 'Total Profit', 'Units Sold', 'Region', 'Item Type', 'Order Date']
for col in required_cols:
    if col not in df.columns:
        print(f"Error: Missing column '{col}' in the dataset.")
        exit()

# Fill missing values to prevent errors
df = df.fillna(0)

# Ensure numeric columns are correct
numeric_cols = ['Total Revenue', 'Total Profit', 'Units Sold']
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce').fillna(0)

# -------------------------------
# KPI Calculations
# -------------------------------
total_revenue = df['Total Revenue'].sum()
total_profit = df['Total Profit'].sum()
avg_order_value = df['Total Revenue'].mean()
profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0

print("\n=== Key Performance Indicators ===")
print(f"Total Revenue: ${total_revenue:,.0f}")
print(f"Total Profit: ${total_profit:,.0f}")
print(f"Average Order Value: ${avg_order_value:,.0f}")
print(f"Profit Margin: {profit_margin:.2f}%")

# -------------------------------
# Deep-Dive Analysis
# -------------------------------
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
df['Order_Month'] = df['Order Date'].dt.to_period('M').astype(str)

# Aggregations
region_profit = df.groupby('Region', dropna=False)['Total Profit'].sum().reset_index()
item_profit = df.groupby('Item Type', dropna=False)['Total Profit'].sum().reset_index()
monthly_revenue = df.groupby('Order_Month', dropna=False)['Total Revenue'].sum().reset_index()

# -------------------------------
# Visualizations
# -------------------------------
sns.set_style("whitegrid")

# Profit by Region
plt.figure(figsize=(8,5))
sns.barplot(x='Region', y='Total Profit', data=region_profit, palette="Blues_d")
plt.title("Profit by Region")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Profit by Item Type
plt.figure(figsize=(8,5))
sns.barplot(x='Item Type', y='Total Profit', data=item_profit, palette="Greens_d")
plt.title("Profit by Item Type")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------
# Monthly Revenue Trend (Matplotlib instead of Plotly)
# -------------------------------
plt.figure(figsize=(9,5))
plt.plot(monthly_revenue['Order_Month'], monthly_revenue['Total Revenue'], marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------------
# Units Sold vs Profit Scatter (Seaborn instead of Plotly)
# -------------------------------
plt.figure(figsize=(8,5))
sns.scatterplot(
    data=df,
    x='Units Sold',
    y='Total Profit',
    hue='Region'
)
plt.title("Units Sold vs Profit by Region")
plt.tight_layout()
plt.show()