import streamlit as st
import pandas as pd
import requests
import os
st.title('SuperKart | Sales prediction')
url=st.text_input('Backend URL',os.getenv('BACKEND_URL','https://superkart-backend-qxsx.onrender.com')).rstrip('/')
def predict(rows):
    r=requests.post(url+'/predict_batch',json=rows,timeout=120); r.raise_for_status(); return r.json()['predictions']
with st.form('single'):
    row={}
    row['Product_Weight']=st.number_input('Weight',min_value=0.,value=12.)
    row['Product_Sugar_Content']=st.selectbox('Sugar',['Regular','Low Sugar','No Sugar'])
    row['Product_Allocated_Area']=st.number_input('Area ratio',0.,1.,.05)
    row['Product_MRP']=st.number_input('MRP',min_value=0.,value=100.)
    row['Store_Size']=st.selectbox('Size',['Small','Medium','High'])
    row['Store_Location_City_Type']=st.selectbox('City',['Tier 1','Tier 2','Tier 3'])
    row['Store_Type']=st.selectbox('Store type',['Supermarket Type1','Supermarket Type2','Departmental Store','Food Mart'])
    row['Product_Id_char']=st.selectbox('Product prefix',['FD','DR','NC'])
    row['Store_Age_Years']=st.number_input('Store age',min_value=0,value=16)
    row['Product_Type_Category']=st.selectbox('Category',['Perishables','Non Perishables'])
    submitted=st.form_submit_button('Predict')
if submitted:
    try: st.metric('Predicted revenue',f'{predict([row])[0]:,.2f}')
    except Exception as e: st.error(str(e))
f=st.file_uploader('Batch CSV',type='csv')
if f and st.button('Predict batch'):
    try:
        d=pd.read_csv(f); d['Predicted_Sales']=predict(d.to_dict('records')); st.dataframe(d); st.download_button('Download CSV',d.to_csv(index=False),'predictions.csv')
    except Exception as e: st.error(str(e))
