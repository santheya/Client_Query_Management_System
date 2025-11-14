**Client Query Management System**

The Client Query Management System allows clients to submit queries and
for support teams to manage them efficiently. The primary goal is to
enhance communication between clients and support agents, improve query
resolution speed, and track query status and performance metrics.

**Business Use Cases:**

1.  Query Submission Interface: Allow clients to submit new queries in
    real-time.

2.  Query Tracking Dashboard: Enable support teams to monitor and manage
    open/closed queries.

3.  Service Efficiency: Measure how quickly support queries are
    resolved.

4.  Customer Satisfaction: Faster query response leads to improved
    satisfaction.

5.  Support Load Monitoring: Identify the most common types of queries
    and backlogs.

**Technology and languages used :**

- **Streamlit:** Describe the interactive elements, data visualizations,
  or real-time updates enabled by Streamlit.

- **MySQL:** Explain the data storage, retrieval, and management aspects
  handled by MySQL.

- **Python :** Pandas and Numpy used

**Setup and Installation:**

### Prerequisites: For Python and streamlit , Visual Studio Code is required and for MySQL server, [MySQL Workbench 8.0.44](https://dev.mysql.com/downloads/workbench/?os=src) is required {#prerequisites-for-python-and-streamlit-visual-studio-code-is-required-and-for-mysql-server-mysql-workbench-8.0.44-is-required}

- <https://code.visualstudio.com/>

- <https://dev.mysql.com/downloads/workbench/>

- **Database Setup:** Below is the database details.

![](media/image1.png){width="6.5in" height="4.133333333333334in"}

Once DB is connected , create the schema - client_query_management

Create the below tables .

1\. create table client_query_management.client_details (Name
varchar(50) primary key, password varchar(100), role char(20) ,email
varchar(50),Phone_number bigint )

2..create table client_query_management.registration (Query_id
varchar(50) primary key, Email_id varchar(50), Phone_number bigint,
Query_heading Varchar(50), Query_description varchar(100), Q_status
varchar(20), opened_date date, closed_date date,username varchar(50))

- **Dependencies:** for python, we need to install streamlit and sql
  connector in visual studio using the below command in terminal

**pip install streamlit**

**pip install mysql-connector-python**

**Overview of project**

**  
**

**First step :** Create a virtual environment in visual studio using
below command in terminal.

**python -m venv clientqueryproject**

and activate the virtual enovironment using the below command.

**G:\Project\clientqueryproject\Scripts\Activate.ps1**

**second step :**

- copy the login.py files under the script folder.

- Then copy client.py and support.py and signup.py files under pages
  folder inside script

**Third step :**

- Run the login file using below command

**streamlit run G:\Project\clientqueryproject\Scripts\login.py**

**Notes :**

It will direct you to webbrowser. Click on create new account and create
a account for both client and support team.
