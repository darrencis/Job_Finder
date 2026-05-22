import collector
from google import genai
from dotenv import load_dotenv
from google.genai import types 
from job_model import JobDataPrompt, JobData, SkillsDetails
import time 

types.GenerateContentConfig

class Extractor:

    # dict_keys(['slug', 'company_name', 'title', 'description', 'remote', 
    # 'url', 'tags', 'job_types', 'location', 'created_at'])

    # paticular skills (what are they looking for python?? or what etc) by their category
    # location sort them by location and see if theres any thing useful there???

    load_dotenv()

    def __init__(self, all_jobs) :
        self.client = genai.Client()
        self.jobs_category = {}
        self.categories = []
        self.num_jobs = len(all_jobs)
        self.initialize_jobs(all_jobs)

    # segment jobs into different categories by their tags (one job can have more than one tag)   
    def initialize_jobs(self, all_jobs) :
        for job in all_jobs :
            tags = job['tags']
            if not tags:
                tags = ["NO-TAGS"]
            for tag in tags:
                if tag not in self.jobs_category :
                    self.jobs_category[tag] = []
                    self.categories.append(tag)
                self.jobs_category[tag].append(job)
    
    # create a pydantic object JobData : Dict[field,Dict[specific_skill, SkillsDetails]]  a dictionary containing
    # different fields of skill and value of their specific skills with additional details like 
    # counts & company names these skills comes from
    def keySkills_catergory(self,tag) :
        job_field = self.jobs_category[tag]
        skill_summary = JobData()
        for job in job_field :

            desc = job['description']
            company_name = job['company_name']

            response = self.gemini_prompt(desc)
            print(f"waiting 5 seconds for the next job ")
            time.sleep(5)
            
            try :
                prompt_data = JobDataPrompt.model_validate_json(response.text)
                for pair in prompt_data.results :

                    if pair.field not in skill_summary.results :
                        skill_summary.results[pair.field] = {}

                    for skills in set(pair.skill_list) :
                        if skills not in skill_summary.results[pair.field] :
                            skill_summary.results[pair.field][skills] = SkillsDetails(count=0,companies=set())
                        skill_summary.results[pair.field][skills].count += 1
                        skill_summary.results[pair.field][skills].companies.add(company_name)

            except Exception as e :
                print(f"Error processing {company_name} : {e}")
        return skill_summary.model_dump()

    # prompt for gemini to extract keywords technical skills into a Json JobDataPrompt schema format 
    def gemini_prompt(self,desc) :
        prompt = f"""
            Extract professional skills, tools, and technical knowledge mentioned in this job description.
            Identify the general field for each skill (e.g 'Python', 'Database', 'Cloud'). Convert to english 
            if the keyword is in other language.
            Job Description :
            {desc}
            """
        response = self.client.models.generate_content(
            model = "gemini-3.1-flash-lite",
            contents=prompt,
            config={
                'response_mime_type' : 'application/json',
                'response_schema' : JobDataPrompt.model_json_schema()
            }
        )
        return response



        


        

    def get_num_category(self, tag) :
        return len(self.jobs_category[tag])
    def get_list_of_category(self) :
        return self.categories

    def extract_keywords(data) :
        pass
    def group_by_Locaiton(data) :
        pass
    def group_by_Company(data) :
        pass
    def group_by_JobPosition(data) :
        pass
        