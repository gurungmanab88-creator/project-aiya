# actions.py (Tool Layer)
import math
import requests

# actions.py
import requests

def web_search(query: str) -> str:
    """
    Perform a real SerpAPI Bing search.
    Requires a SerpAPI key.
    """
    api_key = "c100188646f1b797b3b45e6929c334b290dfd558855e543391b37eac45c90d35"
    endpoint = "https://serpapi.com/search"

    params = {
        "engine": "bing",
        "q": query,
        "count": 3,
        "api_key": api_key
    }

    try:
        response = requests.get(endpoint, params=params)
        response.raise_for_status()
        results = response.json()

        output = []
        for item in results.get("organic_results", []):
            title = item.get("title")
            snippet = item.get("snippet")
            link = item.get("link")
            output.append(f"- {title}: {snippet} ({link})")

        return "\n".join(output) if output else "No results found."
    except Exception as e:
        return f"Search error: {e}"




def calculator(expression: str) -> str:
    """
    Evaluate math expressions safely using Python's math library.
    """
    try:
        result = eval(expression, {"__builtins__": None}, {"math": math})
        return str(result)
    except Exception as e:
        return f"Error: {e}"

def tool_router(user_input: str) -> str | None:
    """
    Decide which tool to call based on user input.
    Returns tool output if matched, otherwise None.
    """
    if "search" in user_input.lower():
        query = user_input.lower().replace("search", "").strip()
        return web_search(query)
    elif any(op in user_input for op in ["+", "-", "*", "/", "^"]):
        return calculator(user_input)
    else:
        return None
