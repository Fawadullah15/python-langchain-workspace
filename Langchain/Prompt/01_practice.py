from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')

prompt = "what is capital of india?"

result = model.invoke(prompt)

print(result.content)



# model
# prompt
#result

