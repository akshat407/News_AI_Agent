from langchain_community.utilities import SerpAPIWrapper
from app.config.settings import SERP_API_KEY
# from app.services.lmm_service import get_ll
from langchain.tools import tool
#Initializing the SerpAPIWrapper with the API key to be used in the application for news search

search = SerpAPIWrapper(serpapi_api_key=SERP_API_KEY)

@tool
def news_search(query: str) -> str:
    """Searches for news articles based on the given query."""
    return search.run(query+"latest news")
