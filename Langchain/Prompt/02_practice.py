from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage , AIMessage, HumanMessage
load_dotenv()

memory = [
        SystemMessage(content = 'Act as a physics Phd')
]
model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')
while True:
        user_input = input('user:')
        memory.append(HumanMessage(content=user_input))
        if user_input == 'exit':
                break
        
        result = model.invoke(memory)
        memory.append(AIMessage(content=result.content))
        print(result.content)
print(memory)





