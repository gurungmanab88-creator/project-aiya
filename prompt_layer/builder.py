from context_layer.browser_context import get_browser_context

def build_prompt(user_input: str, context: str) -> str:
    tab = get_browser_context()
    tab_info = ""
    if tab:
        tab_info = f"\n(Note: You are currently viewing {tab['pageTitle']} at {tab['pageUrl']})"

    return (
        f"{context}{tab_info}\n"
        f"You: {user_input}\n"
        f"Alya: Answer step-by-step and logically, "
        f"but also respond with warmth, encouragement, or empathy when appropriate."
    )
