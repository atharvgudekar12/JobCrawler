import csv


header = ['title', 'company_name', 'address', 'posted_at']


def add_data(jobs):
    with open('./data/jobs.csv', 'w', newline='') as fw:
        writer = csv.DictWriter(fw, fieldnames=header)
        writer.writeheader()
        writer.writerows(jobs)

def read_data():
    with open('./data/jobs.csv', 'r') as fr:
        reader = csv.DictReader(fr)
        headers = next(reader)

        jobs = []

        jobs.append(headers)

        for row in reader:
            jobs.append(row)
    
    return jobs
        