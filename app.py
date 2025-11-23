import streamlit as st
import numpy as np
from model import train

st.title("Hello World AI App")
st.subheader("A simple linear regression model")

# Train the model
model = train()

#SIDEBar
st.sidebar.header("Input Features")
input_values = st.sidebar.slider("select value of x ",1,100,1)

input_array = np.array([[input_values]])

# Make prediction
prediction = model.predict(input_array)

#display results

st.write(f'### Input value :{input_values}')
st.write(f'### Output value :{prediction[0]:.2f}')