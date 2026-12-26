from pydantic import BaseModel, Field
from typing import Optional 

class Validator(BaseModel):
    a : int | float
    b : str = 'fawad'
    c : Optional[int] = None
    d : int = Field(gt=30, lt=100)
    phone : str = Field(max_length=11)

obj = Validator(a=6.8,b= 'fawad', c=None, d =  66, phone= '92345544565')
print (obj)