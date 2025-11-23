import pandas as pd

# Load cleaned data
df = pd.read_csv("cleaned_data.csv")

# 1. Total quantity per category
category_qty = df.groupby('master_category')['qty'].sum()
category_qty.to_csv("category_qty.csv")
print("Saved category-wise quantity.")

# 2. Grand total per port
port_value = df.groupby('port_code')['grand_total'].sum()
port_value.to_csv("port_grand_total.csv")
print("Saved port-wise grand total.")

# 3. Top 5 goods by total_value_inr
top_goods = df.sort_values(by='total_value_inr', ascending=False).head(5)
top_goods[['goods_description','total_value_inr']].to_csv("top5_goods.csv", index=False)
print("Saved top 5 goods by total value.")

# Optional: Summary stats
print(df.describe())
