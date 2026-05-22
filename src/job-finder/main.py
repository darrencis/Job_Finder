# import requests

# base_url = "https://arbeitnow.com/api/job-board-api"

# r = requests.get(base_url)
# data = r.json()

# for job in data['data']:
#     print(f"job title: {job['title']}, company: {job['company_name']}")
#     print("-"*20)

import collector
import extractor

all_jobs = collector.get_job_info(1)
extract = extractor.Extractor(all_jobs)
print(len(extract.jobs_category['IT']))





# for job in all_jobs :
#     tags = job['created_at']
#     print(tags)