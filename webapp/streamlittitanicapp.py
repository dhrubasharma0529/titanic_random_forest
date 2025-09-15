import streamlit as st
import requests
url = "https://207962cc1d66.ngrok-free.app/predict"
st.title("This web app will predict the survival chance on the titanic.")
st.header("Move accordingly and put the values.")
feature_columns = ['Pclass','Sex','Age','SibSp','Parch','Fare']
sample_list = []
for i in feature_columns:
    if i != "Sex":
        z = st.number_input(f"Enter the values for{i}")
        sample_list.append(z)

    else:
        z=st.radio("Enter the gender",['male','female'])
        sample_list.append(z) 
dict_1 = {"input_data":sample_list}
submit = st.button("Enter the submit button")
if submit:
    response =requests.post(url,json=dict_1)
    st.write(response)
    if response.status_code == 200:
        result = response.json()
        st.write(result)
    