import streamlit as st

st.title("My First Website")

st.write("Welcome to my website!")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {name}!")
