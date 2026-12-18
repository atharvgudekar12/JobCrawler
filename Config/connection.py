import mysql.connector

def connect_db():
    mydb = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Atarv@12",
        db = "jobscraping"
    )

    return mydb
