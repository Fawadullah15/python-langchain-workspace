from pydantic import BaseModel

def add(a:float, b:float) ->float:
    return (a+b)
print(add(2,4))

class validator(BaseModel):
    a:float
    b:float
obj = validator(a=2.9,b=2.7)
print(obj)
