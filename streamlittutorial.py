import streamlit as st
import pandas as pd
import numpy as np
st.title("Hello GPT")
name = st.text_input("Ask your Question")

st.write("This is your streamlit app")
st.text("Lets get started!")
name = st.text_input("Enter your name")
if st.button("Greet"):
    st.success(f"Hello {name}!")

#how to upload any file 
uploaded_file = st.file_uploader("Upload a csv", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df)

st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("[Link](https://streamlit.io/)")
st.text_area("Write a message")
st.number_input("Enter a number",min_value=0,max_value=100)
st.slider("Select a range",min_value=0,max_value=100,value=(25,75))
st.selectbox("Select an fruit",options=["Apple","orange","pineapple"])
st.multiselect("Select languages",options=["java","python","c++"])
st.radio("Select gender",options=["Male","Female"])
st.checkbox("I agree to the terms and conditions")
if st.checkbox("Show details"):
 st.write("Here are the details")
#from tag 
with st.form("login form"):
    username = st.text_input("Enter Username")
    password = st.text_input("Password",type="password")
    submittted = st.form_submit_button("Login")
    if submittted:
        st.success(f"Welcome {username}!")


df = pd.DataFrame (np.random.randn(20, 3), columns=["A", "B", "C"])
st.line_chart(df)
st.area_chart(df)
st.bar_chart(df)

st.video("https://www.youtube.com/watch?v=JwSS70SZdyM")
st.image("https://picsum.photos/500/00")