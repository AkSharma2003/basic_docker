from pydantic import BaseModel,Field,computed_field,field_validator
from typing import Literal,Annotated
from conf.city_tier import tier_1_city,tier_2_city,tier_3_city

# pydantic modle to vailidate incoming data
class userInput(BaseModel):
    age:Annotated[int,Field(...,gt=0,lt=120,description='Age of the user')]
    weight:Annotated[float,Field(...,gt=0,description='Weight of the user')]
    height:Annotated[float,Field(...,gt=0,lt=2.5,description='Height of the user')]
    income_lpa:Annotated[int,Field(...,gt=0,lt=120,description='yearly income of the user')]
    smoker:Annotated[bool,Field(...,description='It is smoker or not')]
    city:Annotated[str,Field(...,description='the city taht user belongs to')]
    ocupation:Annotated[Literal['retaireed','freelancer','student','goverment_job','business_owner','unemployeed','private_job'],
                        Field(...,description='occupation of the user')]
    
    

    @field_validator("city")
    @classmethod
    def normalize_city(cls, v: str) -> str:
        return v.strip().title()
    
    @computed_field
    @property
    def bmi(self)->float:
        return self.weight/(self.height**2)
    
    
    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi>30 : return "high"
        elif self.smoker and self.bmi>27: return "medium"
        else : return "low"
        
    @computed_field
    @property
    def age_group(self)->str:
        if self.age<25: return "young"
        elif self.age<45 : return "adult"
        elif self.age<60: return "middle_age"
        else : return "senior"
        
    @computed_field
    @property
    def city_tier(self)->int:
        if self.city in tier_1_city: return 1
        elif self.city in tier_2_city: return 2
        elif self.city in tier_3_city: return 3
        else : raise 
    
