from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
model = ChatOpenAI(model = 'gpt-4.1-nano-2025-04-14')

template = PromptTemplate(
        template = 'generate a joke on topic {topic}',
        input_variables=['topic']
)
