from Config.connection import connect_db

mydb = connect_db()

mycursor = mydb.cursor()

def insertData(jobs):

    if not jobs:
        print("Jobs not found")

    mycursor.execute("""CREATE TABLE IF NOT EXISTS jobs(
    id INT PRIMARY KEY auto_increment,
    title varchar(255),
    company_name VARCHAR(255),
    address VARCHAR(255),
    posted_at date
    )""")

    mycursor.execute("TRUNCATE TABLE jobs")
    query = "INSERT INTO jobs values(null, %s, %s, %s,%s);"


    for job in jobs:
        
    # mycursor.execute(query, (title, company_name, address, posted_at))

        mycursor.execute(query, (job['title'], job['company_name'], job['address'], job['posted_at']))
        mycursor.execute("COMMIT;")


def fetchJobs():

    # if len(q.strip()) > 0:
    #     mycursor.execute(f"SELECT * FROM jobs WHERE title LIKE '%{q}%' limit {limit};")

    # else:
    #     mycursor.execute(f"SELECT * FROM jobs limit {limit}")

    mycursor.execute("SELECT * FROM jobs")
    jobs = mycursor.fetchall()
    return jobs