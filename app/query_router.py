def route(question: str) -> str:
    keywords = ["indirect", "depend", "connected", "chain", "how"]
    for k in keywords:
        if k in question.lower():
            return "MULTI"
    return "SINGLE"
