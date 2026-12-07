from langchain_google_genai import ChatGoogleGenerativeAI
import os 
from dotenv import load_dotenv

load_dotenv()

def get_llm():

    
    llm = ChatGoogleGenerativeAI(
        model = "gemini-2.5-flash",
        temperature =0.4,
        max_retries = 3,
        google_api_key = os.getenv("GOOGLE_API_KEY")
        )
    
    return llm
    
    