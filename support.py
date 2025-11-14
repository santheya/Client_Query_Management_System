import streamlit as st
import numpy as np
import pandas as pd
import mysql.connector
from datetime import datetime
import sqlite3
import time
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
    st.session_state["logged_in"] = True
tab1,tab2, tab3,tab4,tab5 = st.tabs(["Home","New Query", "Search","Tracker","Edit"])
with tab1 :
    st.title(f"Welcome {received_value} !!!")
    st.write(f"Welcome {received_value} to support team. This platform helps you to check and manage Queries")
    st.write(" 1.To submit a new inquiry, navigate to the new query tab.")
    st.write(" 2.To search queries based on status or category,navigate to search tab")
    st.write(" 3.To monitor and track the status of queries and view historical data, proceed to tracker tab")
    st.write(" 4.To change the status of open queries, navigate to edit tab")
    mycursor.execute("select * from client_query_management.registration")
    tot=mycursor.fetchall()
    column_names=('Query id','Email id','Phone number','Query heading','Query description','Status','opened date','closed date','Created by')
    df=pd.DataFrame(tot,columns=column_names)
    df['resolution_duration'] = (df['closed date'] - df['opened date']).dt.total_seconds() / 3600
    avg_resolution_time = df[df['Status'] == 'closed']['resolution_duration'].mean()
    col1,col2,col3=st.columns(3)
    with col1:
        st.metric("Total Tickets", df.shape[0])
    with col2:
        st.metric("Avg Resolution Time (hrs)", f"{avg_resolution_time:.2f}" if not pd.isna(avg_resolution_time) else "N/A")
    with col3:
        st.metric("Closed Tickets", df[df['Status'] == 'closed'].shape[0])
    st.subheader("Resolution Time Distribution")
    st.bar_chart(df[df['Status'] == 'closed']['resolution_duration'].value_counts().sort_index())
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
            st.session_state["shared_value"] = received_value
with tab3:
    st.title("Search Query")
    status=st.selectbox('Status',[' ','Closed','Open'])
    id=st.text_input('Query Id')
    Head=st.text_input('Category')
    submit=st.button(label="Search") 
    if submit:
        query=f"""select * from client_query_management.registration where Query_id=%s or Query_heading=%s or Q_status=%s"""
        data=(id,Head,status)
        mycursor.execute(query,data)
        result=mycursor.fetchall()
        column_names=['Query id','Email id','Phone number','Query heading','Query description','Status','opened date','closed date','Created by']
        df=pd.DataFrame(result,columns=column_names)
        discol=('Query id','Email id','Phone number','Query heading','Query description','Status','opened date','closed date','Created by')
        edited_df = st.data_editor(df,disabled=discol)
with tab4:
    mycursor.execute(f"select * from client_query_management.registration order by Query_id desc")
    result=mycursor.fetchall()
    column_names=['Query id','Email id','Phone number','Query heading','Query description','Status','opened date','closed date','Created by']
    df=pd.DataFrame(result,columns=column_names)
    discol=('Query id','Email id','Phone number','Query heading','Query description','Status','opened date','closed date','Created by')
    edited_df = st.data_editor(df,disabled=discol)
with tab5:
    st.title("Open queries")
    query=f"""select * from client_query_management.registration where  Q_status= 'Open' """
    mycursor.execute(query)
    result=mycursor.fetchall()
    column_names=['Query id','Email id','Phone number','Query heading','Query description','Status','Opened_date','Closed_date','Created by']
    df=pd.DataFrame(result,columns=column_names)
    discol=('Query id','Email id','Phone number','Query heading','Query description','Opened_date','Closed_date','Created by')
    edited_df = st.data_editor (df, disabled=discol)
    if not edited_df.equals(df):
        for index, row in edited_df.iterrows():
            original_row = df.loc[index]
            record_id = row['Query id']
            updates = []
            for col in edited_df.columns:
                if row[col] != original_row[col]:
                    updates.append(f"{col} = %s")
            if updates:
                update_query = f"UPDATE client_query_management.registration SET Q_status = %s ,closed_date =  CURRENT_DATE() WHERE Query_id = %s"
                values = [row[col] for col in edited_df.columns if row[col] != original_row[col]]
                values.append(record_id)
                mycursor.execute(update_query, tuple(values))
                st.write("your query has been updated successfully") 
logout=st.button("Logout")
if logout:
    st.switch_page("login.py")