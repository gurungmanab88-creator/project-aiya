conversation_history = []

def add_to_memory(user_input: str, alya_response: str):
    conversation_history.append(f"You: {user_input}")
    conversation_history.append(f"Alya: {alya_response}")

def get_recent_context(n: int = 5) -> str:
    return "\n".join(conversation_history[-n:])

def clear_memory():
    conversation_history.clear()
