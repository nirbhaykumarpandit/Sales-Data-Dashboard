# 📊 Sales Data Dashboard Project
# Author: Nirbhay Kumar Pandit
# Description: A professional Python dashboard for visualizing sales data (State-wise)

import os
import pandas as pd
import matplotlib.pyplot as plt

# Auto-install pandas/matplotlib if not available
try:
    import pandas as pd
    import matplotlib.pyplot as plt
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas", "matplotlib"])
    import pandas as pd
    import matplotlib.pyplot as plt

# 🧾 Load data
file_path = "sales_data.csv"
if not os.path.exists(file_path):
    print("❌ Error: sales_data.csv not found! Please make sure the file is in this folder.")
    exit()

df = pd.read_csv(file_path)

# 💡 Basic Calculations
df["Total_Sales"] = df["Quantity"] * df["Price"]

total_sales = df["Total_Sales"].sum()
top_product = df.groupby("Product")["Total_Sales"].sum().idxmax()
top_state = df.groupby("State")["Total_Sales"].sum().idxmax()

print("📈 SALES DASHBOARD SUMMARY")
print("-" * 35)
print(f"Total Sales: ₹{total_sales:,.2f}")
print(f"Top Performing Product: {top_product}")
print(f"Top Performing State: {top_state}")
print("-" * 35)

# 📊 State-wise Sales Chart
state_sales = df.groupby("State")["Total_Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(state_sales.index, state_sales.values)
plt.title("State-wise Total Sales", fontsize=14, fontweight='bold')
plt.xlabel("State")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=30)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# 🧩 Product-wise Sales Pie Chart
product_sales = df.groupby("Product")["Total_Sales"].sum()

plt.figure(figsize=(7, 7))
plt.pie(product_sales, labels=product_sales.index, autopct='%1.1f%%', startangle=140)
plt.title("Product-wise Sales Share")
plt.tight_layout()
plt.show()
