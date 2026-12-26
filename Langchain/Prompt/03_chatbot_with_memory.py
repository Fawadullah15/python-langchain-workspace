from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 

load_dotenv()

model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')
memory = []

while True: 
    prompt = input('You: ')
    memory.append(prompt)

    if prompt == 'exit':
        break 

    result = model.invoke(memory)
    memory.append(result.content)
    print("AI:" ,result.content)

print(memory)