from langchain_openai import ChatOpenAI 
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
load_dotenv()
model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14') 
messages = [
    # It contains system message, human and ai messages. 
    SystemMessage(content='Act as an expert in Current Affairs.')
]
while True: 
    user_input = input('You: ')
    messages.append(HumanMessage(content=user_input)) 
    if user_input == 'exit':
        break 
    result = model.invoke(messages)
    messages.append(AIMessage(content=result.content))
    print(result.content)
print(messages)
