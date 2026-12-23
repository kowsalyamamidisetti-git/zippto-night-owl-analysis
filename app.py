import streamlit as st
import pandas as pd

st.title("Zippto Night Owl - Dashboard")
df = pd.read_csv('orders_clean.zip', parse_dates=['created_at_ist'])

city = st.selectbox("City", ["All"] + sorted(df['city'].unique().tolist()))
if city != "All":
    df = df[df['city']==city]

night = st.selectbox("Hour Band", ["All","Day","Night"])
if night=="Day":
    df = df[df['is_night']==False]
if night=="Night":
    df = df[df['is_night']==True]

st.metric("Orders", len(df))
st.metric("GMV", f"Rs {df['gmv'].sum():,.0f}")
st.metric("AOV", f"Rs {df['gmv'].mean():.0f}")
st.metric("On-time %", f"{(df['delivered_minutes']<=df['promised_minutes']).mean()*100:.1f}%")
st.bar_chart(df.groupby('city')['gmv'].sum())
st.bar_chart(df.groupby(df['created_at_ist'].dt.date)['order_id'].count())