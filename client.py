import streamlit as st
import numpy as np
import pandas as pd
import mysql.connector
from datetime import datetime
import sqlite3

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
if "shared_value" in st.session_state:
    received_value = st.session_state["shared_value"]
tab1,tab2, tab3 = st.tabs(["Home","New Query", "Tracker"])
with tab1 :
    st.title(f"Welcome {received_value} !!!")
    st.write("Welcome to the Client Query Management System. This platform allows you to efficiently create, track your Query")
    st.write(" 1.To submit a new client inquiry, navigate to the Query Creation tab.")
    st.write(" 2.To monitor the status of existing queries and view historical data, proceed to tracker tab")
with tab2:
    st.title("**Query submission form**")
    status = 'Open'
    with st.form("my_form", clear_on_submit=True):
        email=st.text_input("Email ID")
    ##contact=st_phone_number("Contact Number", placeholder="xxxxxx", default_country="INDIA")
        contact=st.text_input("Contact Number")
        Qhead=st.text_input("Query Heading")
        Query=st.text_area("Query description")
        submit=st.form_submit_button(label="Submit")
        if submit:
            mycursor.execute(f"select max(Query_id) from client_query_management.registration ")
            num= mycursor.fetchone()
            if num:
                 last_value = num[0]
                 numerical_part_str = last_value[len(num):] 
                 numerical_part_int = int(numerical_part_str)
                 new_numerical_part_int = numerical_part_int + 1
                 new_numerical_part_formatted = str(new_numerical_part_int).zfill(3)     
                 new_varchar_value = f"Q{new_numerical_part_formatted}"
            insert_query=""" INSERT INTO client_query_management.registration (Query_id,Email_id,Phone_number,Query_heading,Query_description,Q_status,opened_date,username) VALUES (%s,%s,%s,%s,%s,%s,%s,%s) """
            data = (new_varchar_value,email,contact,Qhead,Query,status,datetime.now(),received_value)
            mycursor.execute(insert_query,data)
            st.write (f"{received_value} Your query has been submitted and your Query id is {new_varchar_value}")
            st.write("You can now navigate to tracker tab to track the query")
with tab3:
       st.title("**Query tracker**")
       Query = """select * from client_query_management.registration where username =%s """
       data=(received_value,)
       mycursor.execute(Query,data)
       num= mycursor.fetchall()
       column_names=['Query id','Email id','Phone number','Query heading','Query description','Status','opened date','closed date','created by']
       df=pd.DataFrame(num,columns=column_names)
       discol=('Query id','Email id','Phone number','Query heading','Query description','Status','opened date','closed date','created by')
       edited_df = st.data_editor(df,disabled=discol)
logout=st.button("Logout")
if logout:
    st.switch_page("login.py")
