from langchain_groq import ChatGroq
from app.config.settings import GROQ_API_KEY

#Initializing the ChatGroq LLM with the API key and model parameters to be used in the application
def get_llm():
    return ChatGroq(
    api_key = GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0.7
    )


    

