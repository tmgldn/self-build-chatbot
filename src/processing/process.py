from typing import Any, Tuple, Dict


def process(user_input: str, context: Dict[str, Any]) -> Tuple[str, bool]:
    if user_input.lower() == "quit":
        return ("Goodbye!", True)
    elif "my name is" in user_input.lower():
        name = user_input.split("my name is")[-1].strip()
        context["name"] = name
        return (f"Nice to meet you, {name}!", False)
    elif "name" in context:
        return (f"Hi {context['name']}, you said: {user_input}", False)
    else:
        return (f"You said: {user_input}", False)
