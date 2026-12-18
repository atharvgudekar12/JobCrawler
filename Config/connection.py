import mysql.connector

def connect_db():
    mydb = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Password",
        db = "jobscraping"
    )

    return mydb
