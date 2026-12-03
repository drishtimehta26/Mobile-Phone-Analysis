import pandas as pd

df = pd.read_csv("mobile_data.csv")

print("Mobile Phone Dataset")
print(df)

print("\nTotal Phones:", len(df))

print("Average Price:", df["Price_INR"].mean())

print("\nMost Expensive Phone:")
print(df.loc[df["Price_INR"].idxmax()])

print("\nCheapest Phone:")
print(df.loc[df["Price_INR"].idxmin()])

# Average price by brand
print("\nAverage Price by Brand:")

brand_price = df.groupby("Brand")["Price_INR"].mean()

print(brand_price)

# Average price according to RAM
print("\nRAM vs Average Price:")

ram_price = df.groupby("RAM_GB")["Price_INR"].mean()

print(ram_price)



import matplotlib.pyplot as plt

brand_price = df.groupby("Brand")["Price_INR"].mean()

plt.figure(figsize=(8, 5))

brand_price.plot(kind="bar")

plt.title("Average Mobile Price by Brand")
plt.xlabel("Mobile Brand")
plt.ylabel("Average Price (INR)")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Graph 1: Brand vs Average Price (Horizontal Bar)
brand_price = df.groupby("Brand")["Price_INR"].mean().sort_values()

plt.figure(figsize=(10, 5))
brand_price.plot(kind="barh", color="teal")
plt.title("Average Mobile Price by Brand")
plt.xlabel("Average Price (INR)")
plt.ylabel("Mobile Brand")
plt.grid(axis="x", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()



# Graph 2: RAM vs Average Price

ram_price = df.groupby('RAM_GB')['Price_INR'].mean()

plt.figure(figsize=(10, 5))
ram_price.plot(kind='bar', color='skyblue')

plt.title('RAM vs Average Mobile Price')
plt.xlabel('RAM')
plt.ylabel('Average Price')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
print(df.columns)


# Graph 3: Storage vs Average Price

storage_price = df.groupby('Storage_GB')['Price_INR'].mean()

print("\nStorage vs Average Price:")
print(storage_price)

plt.figure(figsize=(10, 5))
storage_price.plot(kind='bar', color='orange')

plt.title('Storage vs Average Mobile Price')
plt.xlabel('Storage (GB)')
plt.ylabel('Average Price (INR)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()




# Graph 5: Top 10 Expensive Mobiles

top_10 = df.nlargest(10, 'Price_INR')

plt.figure(figsize=(12, 6))

plt.bar(top_10['Model'], top_10['Price_INR'], color='purple')

plt.title('Top 10 Most Expensive Mobile Phones')
plt.xlabel('Mobile Model')
plt.ylabel('Price (INR)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()





# Final Dashboard

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Graph 1: Brand vs Average Price
brand_price.plot(kind='bar', ax=axes[0, 0], color='skyblue')
axes[0, 0].set_title('Brand vs Average Price')
axes[0, 0].set_xlabel('Brand')
axes[0, 0].set_ylabel('Price (INR)')

# Graph 2: RAM vs Average Price
ram_price.plot(kind='line', marker='o', ax=axes[0, 1], color='green')
axes[0, 1].set_title('RAM vs Average Price')
axes[0, 1].set_xlabel('RAM (GB)')
axes[0, 1].set_ylabel('Price (INR)')

# Graph 3: Storage vs Average Price
storage_price.plot(kind='bar', ax=axes[1, 0], color='orange')
axes[1, 0].set_title('Storage vs Average Price')
axes[1, 0].set_xlabel('Storage (GB)')
axes[1, 0].set_ylabel('Price (INR)')

# Graph 4: Price Range Distribution
df['Price_Range'] = pd.cut(
    df['Price_INR'],
    bins=[0, 15000, 30000, float('inf')],
    labels=['Budget', 'Mid-range', 'Premium']
)

df['Price_Range'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%',
    ax=axes[1, 1]
)

axes[1, 1].set_title('Price Range Distribution')
axes[1, 1].set_ylabel('')

plt.tight_layout()
plt.savefig("mobile_dashboard.png", dpi=300)
plt.show()