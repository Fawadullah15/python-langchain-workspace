from pydantic import BaseModel , Field
from typing import Optional
class Validator(BaseModel):
    x : int
    y : 5.0
    z : Optional[int] = None