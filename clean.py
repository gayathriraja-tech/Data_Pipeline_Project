import pandas as pd
import re

# 1. Load your file
file_path = r"C:\Users\Gayathri\Downloads\Siddharth_Associates_sample data 2.xlsx - Sheet1 (1).csv"
df = pd.read_csv(file_path)

# 2. Remove duplicates
df.drop_duplicates(inplace=True)

# 3. Remove fully empty rows
df.dropna(how="all", inplace=True)

# 4. Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 5. Merge duplicate columns if any
df['qty'] = df['qty'].fillna(df.get('quantity'))
df['unit_of_measure'] = df['unit_of_measure'].fillna(df.get('unit'))
df.drop(['quantity','unit'], axis=1, inplace=True, errors='ignore')

# 6. Convert numeric columns
num_cols = ['qty', 'unit_price_inr', 'total_value_inr', 'unit_price_usd', 'total_value_usd', 'duty_paid_inr']
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# 7. Extract Model Number (simple regex)
def extract_model(text):
    if pd.isna(text):
        return None
    match = re.search(r"[A-Za-z]*\d+[A-Za-z\d]*", text)
    return match.group(0) if match else None

df["model_number"] = df["goods_description"].apply(extract_model)

# 8. Create Grand Total
df["grand_total"] = df["total_value_inr"] + df["duty_paid_inr"]

# 9. Save cleaned file
output_path = "cleaned_data.csv"
df.to_csv(output_path, index=False)

print("Cleaning Complete! Saved as cleaned_data.csv")
