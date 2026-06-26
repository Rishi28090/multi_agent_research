from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from rich import print
from tavily import TavilyClient
import os

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str) -> str:
    """SEARCH  THE WEB RECENT AND RELIABLE INFORMATION ON A TOPIC. RETURNS TITLES,URL,SNIPPET"""
    results=tavily.search(
        query=query,
        max_results=3)
    
    OUT=[]
    for r in results['results']:
        OUT.append(
           f"Title:{r['title']}\nURL:{r['url']}\nSnippet:{r['content'][:300]}\n"
        )
       
    return "\n".join(OUT)
    


@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
    

