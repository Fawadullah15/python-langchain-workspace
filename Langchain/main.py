from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')
prompt = 'who is the best football player'
result = model.invoke(prompt)
print(result.content)


from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
model = ChatOpenAI(model = 'sk-skdjkjdw')
prompt = "what is the capital of america"
result = model.invoke(prompt)
print(result.content)


