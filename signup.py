import streamlit as st
import numpy as np
import pandas as pd
import mysql.connector
import hashlib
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
st.title("**Create an account**")
with st.form("my_form", clear_on_submit=True):
    username=st.text_input(label="UserName")
    password = st.text_input("Password",type="password")
    confirm = st.text_input("Confirm Password",type="password")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    Role=st.selectbox("Role",["client","Support_team"])
    email=st.text_input("Email ID")
    contact=st.text_input("Contact Number")
    submit_button = st.form_submit_button(label='submit')
    if submit_button :
        query="""select Name from client_query_management.client_details"""
        mycursor.execute(query)
        num= mycursor.fetchall()
        data=[num]
        if username in data :
            st.error("username already exist")
        elif password == confirm :
            insert_query=""" INSERT INTO client_query_management.client_details (Name, password, role,email,Phone_number) VALUES (%s,%s,%s,%s,%s) """
            data = (username,hashed_password,Role,email,contact)
            mycursor.execute(insert_query,data)
            st.write("your account has been creates successfully. You can now login to continue")
        else:
            st.error("confirm a correct password")
login=st.button("login")
if login:
    st.switch_page("login.py")
