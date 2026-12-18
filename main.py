from functions.database import insertData, fetchJobs
from functions.Json import addJson, load_data
from functions.CsvF import add_data , read_data
from Scrapper.scrapper import scrapeData

# while True:

#     print("""
#         ----------------- Web Scrapper project -----------------

#         1) Write
#         2) Read
#         3) Exit


# """)

#     choice = int(input("Enter your choice"))

#     match(choice):
#         case 1:
#             Jobs = scrapeData()
#             print("""
#                     ----------------- Web Scrapper project -----------------
            
#                     1) Write Json
#                     2) Write CSV
#                     3) Write Database
            
#             """)

#             wchoice = int(input("Enter your choice"))

#             if wchoice == 1:
#                 addJson(Jobs)
#             elif wchoice == 2:
#                 add_data(Jobs)

                

#         case 2:
#             print("selected to read")
#         case 3:
#             print("Exiting app")
#             break;
#         case True:
#             print("invalid choicess")


while True:

    print("""
        ------------------- Web Scrapper -------------------
        1) Write
        2) Read
        3) Exit
""")

    choice = int((input("Enter your choice : ")))

    match(choice):

        case 1:
            Jobs = scrapeData()
            print("""
                    ------------------- Web Scrapper -------------------
                    1) Write json
                    2) Write csv
                    3) Write Database
            """)

            Wchoice = int(input("Enter your choice: "))

            if Wchoice == 1:
                addJson(Jobs) 
            elif Wchoice == 2:
                add_data(Jobs)
            elif Wchoice == 3:
                insertData(Jobs)

        case 2:
            print("""
                    ------------------- Web Scrapper -------------------
                    1) Read json
                    2) Read csv
                    3) Read Database
             """)

            Wchoice = int(input("Enter your choice: "))

            if Wchoice == 1:
                jobs = load_data()

                for job in jobs:
                    print(f"Title: {job['title']},  Company: {job['company_name']},  Address: {job['address']},  Date: {job['posted_at']}")

            elif Wchoice == 2:
                rows = read_data()

                for row in rows:
                    print(row)

            elif Wchoice == 3:
                jobs = fetchJobs()

                for job in  jobs:
                    print(job)

        case 3:
            break
        case True:
            print("invalid choice")