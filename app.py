import streamlit as st
import numpy as np

st.title("Laptop Price Predictor")

# Sample values
companies = ['Dell', 'HP', 'Lenovo', 'Apple', 'Asus']
types = ['Ultrabook', 'Gaming', 'Notebook', 'Netbook']
cpu_brands = ['Intel Core i5', 'Intel Core i7', 'AMD Ryzen 5']
gpu_brands = ['Nvidia', 'Intel', 'AMD']
oses = ['Windows', 'Mac', 'Linux']

# Inputs
company = st.selectbox('Brand', companies)
laptop_type = st.selectbox('Type', types)
ram = st.selectbox('RAM (in GB)', [2, 4, 6, 8, 12, 16, 24, 32, 64])
weight = st.number_input('Weight of the Laptop')
touchscreen = st.selectbox('Touchscreen', ['No', 'Yes'])
ips = st.selectbox('IPS Display', ['No', 'Yes'])
screen_size = st.slider('Screen Size (in inches)', 10.0, 18.0, 15.6)
resolution = st.selectbox('Screen Resolution', [
    '1920x1080', '1366x768', '1600x900',
    '3840x2160', '2560x1440'
])
cpu = st.selectbox('CPU Brand', cpu_brands)
hdd = st.selectbox('HDD (in GB)', [0, 128, 256, 512, 1024, 2048])
ssd = st.selectbox('SSD (in GB)', [0, 128, 256, 512, 1024])
gpu = st.selectbox('GPU Brand', gpu_brands)
os = st.selectbox('Operating System', oses)

# Prediction mockup
if st.button('Predict Price'):
    # Convert resolution to PPI
    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])
    ppi = ((X_res**2 + Y_res**2) ** 0.5) / screen_size

    # Dummy logic to simulate prediction
    base_price = 20000
    price = base_price + ram*500 + ssd*2 + hdd*1 + (1 if touchscreen == 'Yes' else 0)*2000 + (1 if ips == 'Yes' else 0)*1500
    price += ppi * 10 + weight * 100

    st.success(f"Estimated Laptop Price: ₹{int(price):,}")
