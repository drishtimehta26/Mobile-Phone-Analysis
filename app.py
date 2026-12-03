import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Mobile Phone Analysis")

st.title("📱 Mobile Phone Data Analysis")

df = pd.read_csv("mobile_data.csv")

st.subheader("Mobile Phone Dataset")
st.dataframe(df)

st.subheader("Dataset Statistics")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Phones", len(df))

with col2:
    st.metric(
        "Average Price",
        f"₹{df['Price_INR'].mean():,.2f}"
    )

st.subheader("Most Expensive Phone")
st.write(df.loc[df["Price_INR"].idxmax()])

st.subheader("Cheapest Phone")
st.write(df.loc[df["Price_INR"].idxmin()])

st.subheader("Average Price by Brand")

brand_price = df.groupby("Brand")["Price_INR"].mean()

fig, ax = plt.subplots()
brand_price.plot(kind="bar", ax=ax)
ax.set_ylabel("Price (INR)")
ax.set_xlabel("Brand")
st.pyplot(fig)

st.subheader("Average Price by RAM")

ram_price = df.groupby("RAM_GB")["Price_INR"].mean()
st.bar_chart(ram_price)