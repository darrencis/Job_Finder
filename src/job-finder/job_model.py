from pydantic import BaseModel
from typing import Dict, List,Set

class SkillsDetails(BaseModel) :
    count : int = 0
    companies : Set[str] = set()

class JobData(BaseModel) :
    results : Dict[str, Dict[str,SkillsDetails]] = {}

class JobDataPrompt(BaseModel) :
    results : List[SkillsPrompt]

class SkillsPrompt(BaseModel) :
    field : str 
    skill_list : List[str]
    