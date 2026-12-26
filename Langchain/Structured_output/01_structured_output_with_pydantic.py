from langchain_openai import ChatOpenAI 
from dotenv import load_dotenv
from typing import Optional, Literal 
from pydantic import BaseModel, Field 

load_dotenv()

model = ChatOpenAI(model = "gpt-4.1-nano-2025-04-14")

prompt = 'what is the capital of india? Give me answer in python list form'

result = model.invoke(prompt)
print(result.content)