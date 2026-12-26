from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')

while True: 
    prompt = input('You: ')
    if prompt == 'exit':
        break 
    result = model.invoke(prompt)
    print("AI:" ,result.content)
