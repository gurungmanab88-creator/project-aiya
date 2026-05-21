from memory_layer.memory import get_recent_context

def build_prompt(user_input: str) -> str:
    context = get_recent_context()
    return f"{context}\nYou: {user_input}\nAlya: Answer logically and step by step."
