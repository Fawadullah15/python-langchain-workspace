from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 
from langchain_core.prompts import PromptTemplate
load_dotenv()
model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')

template = PromptTemplate (
    template = 'generate joke on the following topic \n {topic}',
    input_variables=['topic']

        )

user_input = input("Enter topic: ")

prompt = template.invoke({'topic':user_input})
result = model.invoke(prompt)
print(result.content)








# class student:
#     def __init__(self, name, age):
#         self.st_name = name
#         self.st_age = age

# obj = student('fawad',21)
# obj.st_name