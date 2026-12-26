from pydantic import BaseModel

class member(BaseModel):
    name = str
    age = int

obj = member(name = 'fawad',age = 21)
print(obj)