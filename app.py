import streamlit as st
import pandas as pd
import numpy as np

st.title('My first streamlit application')
st.header('This is a header')
st.text('Hello world !')

value=st.slider('Select a value',0,100,50)

st.write('Enter your age below')
name=st.text_input('Name', 'John Doe')
age=st.number_input('Age',0,120,45)

if st.button('Submit'):
    st.write(f'Name: {name}')
    st.write(f'Age: {age}')






