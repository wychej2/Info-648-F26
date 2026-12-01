import pandas as pq
import streamlit as st

st.title("Churn baby Churn")

df=pd.read_csv("Telco_customer_churn.csv")

#add in filter
contract = st.selectbox("Contract",df["Contract"].unique())

filtered = df[df["Contract"] == contract]

#write some metrics
st.write("Customers:", len(filtered))
st.write("Churn rate:", round(filtered["Churn Value"].mean(), 3))
st.write("I like Penguins")

st.dataframe(filtered)

#lets add a barchart
churn_by_internet = filtered.groupby("Internet Service")["Churn Value"].mean()
st.bar_chart(churn_by_internet)

#lets add a line chart
churn_by_internet = filtered.groupby("Internet Service")["Churn Value"].mean()
st.line_chart(churn_by_internet)
