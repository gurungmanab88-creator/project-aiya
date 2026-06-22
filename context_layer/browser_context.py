# context_layer/browser_context.py

edge_all_open_tabs = [
    {
        "pageTitle": "Home - Microsoft Azure",
        "pageUrl": "https://portal.azure.com/?utm_source=copilot.com",
        "tabId": 338500697,
        "isCurrent": True
    }
]

def get_browser_context():
    """
    Returns info about the current active tab.
    """
    current_tab = next((tab for tab in edge_all_open_tabs if tab["isCurrent"]), None)
    return current_tab
