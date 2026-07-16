from pydantic import BaseModel,Field
from typing import Dict


class predectionResponse(BaseModel):
    predicted_category:str=Field(
        ...,
        description="The predicted insurance premium category",
        examples=["Heigh"]
    )
    
    confidance:float=Field(
        ...,
        description="Model's confidance source for the predicted class (range: 0 to 1)",
        examples=[0.56]
    )
    
    class_probabilities:Dict[str,float]=Field(
        ...,
        description="probability destribution macross all posible classes",
        examples=[{"Low":0.01,"Medium":0.56,"Heigh":0.43}]
    )
