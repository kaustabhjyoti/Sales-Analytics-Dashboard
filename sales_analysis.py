import pandas as pd  

df = pd.read_csv("sales_data.csv")
print(df.head())

df["Revenue"] = df["Quantity"] * df["Price"]
print(df)

print("Total Revenue: ", df["Revenue"].sum())

product_sales = df.groupby("Product")["Revenue"].sum()

print(product_sales)

region_sales = df.groupby("Region")["Revenue"].sum()
print(region_sales)

import matplotlib.pyplot as plt  
plt.figure(figsize=(8,5))

region_sales.plot(kind = "bar")

plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (Rs.)")

plt.grid(True)
plt.show()

month_sales = df.groupby("Month")["Revenue"].sum()
print(month_sales)

month_sales.plot(kind = "bar")

plt.title("Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")

plt.grid(True)
plt.show()


plt.figure(figsize=(7,7))

product_sales.plot(kind="pie", autopct = "%1.1f%%")

plt.title("Revenue Share by Product")
plt.ylabel("")

plt.show()


fig, axes = plt.subplots(2,2, figsize=(12,8))

product_sales.plot(kind="bar", ax=axes[0,0])
axes[0,0].set_title("Revenue by Product")
axes[0,0].grid(True)

region_sales.plot(kind="bar", ax=axes[0,1])
axes[0,1].set_title("Revenue by Region")
axes[0,1].grid(True)

month_sales.plot(kind="bar", ax=axes[1,0])
axes[1,0].set_title("Revenue by Month")
axes[1,0].grid(True)

product_sales.plot(kind="pie", autopct = "%1.1f%%", ax=axes[1,1])
axes[1,1].set_title("Revenue Share by Product")
axes[1,1].set_ylabel("")
plt.tight_layout()

plt.savefig("sales_dashboard.png")
plt.show()
