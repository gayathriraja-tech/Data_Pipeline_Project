import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("cleaned_data.csv")

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Fill missing master_category
if 'master_category' in df.columns:
    df['master_category'] = df['master_category'].fillna('Unknown')
else:
    print("Warning: master_category column missing")
    df['master_category'] = 'Unknown'

# 1. Top categories by quantity
if df['master_category'].notna().any():
    cat_qty = df.groupby('master_category')['qty'].sum().sort_values(ascending=False)
    if not cat_qty.empty:
        cat_qty.plot(kind='bar', title='Top Categories by Quantity')
        plt.ylabel('Quantity')
        plt.tight_layout()
        plt.savefig("top_categories.png")
        plt.close()
        print("Saved chart: top_categories.png")
    else:
        print("No data available for category plot")
else:
    print("Skipping category plot – no data")

# 2. Port-wise grand total
if 'port_code' in df.columns and df['port_code'].notna().any():
    port_total = df.groupby('port_code')['grand_total'].sum().sort_values(ascending=False)
    if not port_total.empty:
        port_total.plot(kind='bar', title='Port-wise Grand Total', color='orange')
        plt.ylabel('Grand Total (INR)')
        plt.tight_layout()
        plt.savefig("port_grand_total.png")
        plt.close()
        print("Saved chart: port_grand_total.png")
    else:
        print("No data available for port plot")
else:
    print("Skipping port plot – no data")

# 3. Monthly grand total trend
if df['date'].notna().any():
    monthly = df.groupby(df['date'].dt.to_period('M'))['grand_total'].sum()
    if not monthly.empty:
        monthly.plot(kind='line', marker='o', title='Monthly Grand Total Trend')
        plt.ylabel('Grand Total (INR)')
        plt.tight_layout()
        plt.savefig("monthly_trend.png")
        plt.close()
        print("Saved chart: monthly_trend.png")
    else:
        print("No data available for monthly trend")
else:
    print("Skipping monthly trend plot – no valid dates")

