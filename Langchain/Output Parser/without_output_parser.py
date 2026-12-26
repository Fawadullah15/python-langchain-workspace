from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 
from langchain_core.prompts import PromptTemplate
load_dotenv()
model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')
template1 = PromptTemplate(
    template = 'Generate a joke on the following topic \n {joke}',
    input_variables=['joke']
)
template2 = PromptTemplate(
    template = 'Generate an explanation of the following  \n {topic}',
    input_variables=['topic']
)
prompt1 = template1.invoke({'joke':'ai'})
result1 = model.invoke(prompt1)
prompt2 = template2.invoke({'topic':result1.content})
result2 = model.invoke(prompt2)
print(result2.content)

