import requests

base_url = "https://arbeitnow.com/api/job-board-api"

# request get to Arbeitnow API and retrieve 100 jobs data and place inside a dictionary 
def get_job_info(num):
    page_number = 1
    all_jobs = []
    while page_number <= num:
        response = requests.get(f"{base_url}?page={page_number}")
        if response.status_code == 200:
            data = response.json()
            all_jobs.extend(data['data'])
            page_number += 1 
        else : 
            print(f"Failed to retreive data{response.status_code}")
    return all_jobs
