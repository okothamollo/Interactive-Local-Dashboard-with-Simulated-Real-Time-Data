import streamlit as st
import pandas as pd
from datetime import datetime,timedelta

#--- Configuration ---#
st.set_page_config(layout="wide",page_title="Dynamic Data Dashboard")

#--- Function to load Data ---#
@st.cache_data(ttl=600) # Cache data for 10 minutes
def load_data():
    data=pd.read_csv('synthetic_data.csv')
    data['timestamp']=pd.to_datetime(data['timestamp'])
    st.success("Data loaded successfully")
    return data

#--- Main Application ---#
st.title("Dynamic Synthetic Data Dashboard")
# Refresh button
if st.button("Refresh Data"):
   st.cache_data.clear() # Clear cache to force reload
   st.rerun() # Rerun the app to apply the new data

data=load_data()

st.subheader("Data Overview")
st.write(f'Total rows: {len(data)}')
st.dataframe(data.head())

#--- Interactive Widget ---#
st.subheader("Interactive Widgets")
# Category filter
available_categories=['All']+sorted(data['Category'].unique().tolist())
selected_category=st.selectbox("Select Category",available_categories)
# Initialize filtered_data
filtered_data=data
if selected_category!='All':
    filtered_data=data[data['Category']==selected_category]
st.write(f'Filtered rows: {len(filtered_data)}')
st.dataframe(filtered_data.head())
