import requests
import os

def search_github(query: str):
    """
    Searches GitHub for top repositories based on a query.
    Returns a list of repos with name, star count, and link.
    """
    url = f"https://api.github.com/search/repositories?q={query}&sort=stars&per_page=3"
    
    # Optional: Use a GITHUB_TOKEN for higher rate limits
    token = os.getenv("GITHUB_TOKEN")
    headers = {"Authorization": f"token {token}"} if token else {}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Raises exception for 4xx/5xx errors
        
        items = response.json().get('items', [])
        if not items:
            return "No repositories found for this query."
            
        return [
            {
                "full_name": item["full_name"],
                "stars": item["stargazers_count"],
                "url": item["html_url"],
                "description": item["description"][:100] + "..." # Truncate for the LLM
            }
            for item in items
        ]
    except Exception as e:
        return f"GitHub API Error: {str(e)}"