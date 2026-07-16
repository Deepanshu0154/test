import streamlit as st

name = st.text_input("Enter Name")
password = st.text_input("enter password")
st.radio("Gender" , ["M" , "F"])

btn = st.button("Click it")

if btn:

    if name=='deepanshu' and password=='1234':
        st.success('login')
        st.balloons()

    else:
        st.error("login failed")
        st.snow()



