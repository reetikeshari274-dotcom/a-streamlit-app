import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="My First App", page_icon="🚀")

st.title("🚀 Mera Pehla Streamlit App!")
st.write("Ye ek interactive data dashboard hai jo 5 minute me deploy hua hai.")

name = st.text_input("Apna naam likhein:", "Developer")
st.success(f"Welcome, {name}! Aapka Streamlit app live chal raha hai.")

st.subheader("📊 Random Sample Chart")
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
st.line_chart(chart_data)
