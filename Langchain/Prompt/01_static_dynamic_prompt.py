from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')

prompt = input('what your question?')


result = model.invoke(prompt)

print(result.content)