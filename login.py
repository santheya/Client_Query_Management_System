import streamlit as st
import numpy as np
import pandas as pd
import mysql.connector
import hashlib
import base64
#SQL Connection
mydb = mysql.connector.connect(
        host = "127.0.0.1",
        user = "root",
        password = "Passw0rd",
        database='client_query_management',
        autocommit = True)
mycursor = mydb.cursor()
st.set_page_config(
    page_title=None,
    layout="centered",  # or "centered"
    initial_sidebar_state="collapsed"
)
hide_st_style = """
    <style>
    /* Hide sidebar completely */
    [data-testid="stSidebar"] {
        display: none;
    }

    /* Hide the sidebar nav and collapse icon */
    [data-testid="stSidebarNav"], [data-testid="collapsedControl"] {
        display: none;
    }

    /* Optional: Hide menu and footer */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
"""
st.markdown(hide_st_style, unsafe_allow_html=True)
#Title
st.title("**Login Page**")
st.session_state["logged_in"] = False
form = st.form(key='Login page')
username = st.text_input(label="UserName")
password = st.text_input("Password",type="password")
hashed_password = hashlib.sha256(password.encode()).hexdigest()
Role=st.selectbox("Role",["client","support_team"])
submit_button = st.button(label='Login')
create=st.button("Create an account for new users")
if create :
    st.switch_page("pages/signup.py")
if submit_button:
    query="""select * from client_query_management.client_details where Name =%s and password =%s """
    data=(username,hashed_password)
    mycursor.execute(query,data)
    num= mycursor.fetchone()
    if num:
        role_query="""select * from client_query_management.client_details where Name =%s and password =%s and role=%s """
        data=(username,hashed_password,Role)
        mycursor.execute(role_query,data)
        result= mycursor.fetchone()
        if Role == "client" :
            st.session_state["shared_value"]=username
            st.session_state["logged_in"] = True
            st.switch_page("pages/client.py")
        elif Role == "support_team" :
            st.session_state["shared_value"]=username
            st.session_state["logged_in"] = True
            st.switch_page("pages/support.py")
            st.write(3)
    else:
        st.error(f"username/Password is invalid")



    