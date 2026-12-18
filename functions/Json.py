import json
from json import JSONDecodeError

Jobs = []

# try:
#     with open("./data/Jobs.json", 'x') as fc:
#         pass
# except:
#     pass

# try:
#     with open("./data/Jobs.json", 'r') as fr:
#         jobs_list = json.load(fr)
#         print(jobs_list)

# except JSONDecodeError as e:
#     with open("./data/Jobs.json", 'w') as fw:
#         json.dump(Jobs, fw)

def load_data():
    with open("./data/Jobs.json", 'r') as fr:
        jobs_list = json.load(fr)
        return jobs_list

def addJson(jobs):
    with open("./data/Jobs.json", 'w') as fw:
        json.dump(jobs, fw, indent=4)