#importing the API KEYS of serp and groq from the .env file and storing them in variables to be used in the code

import os
from dotenv import load_dotenv
load_dotenv()
SERP_API_KEY = os.getenv("SERP_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
