def classify(text: str) -> dict:
    text = text.casefold().strip()
    if not text:
        raise ValueError("Empty incident")
    if "server down" in text or "outage" in text:
        return {"category": "infra", "priority": "high"}
    if "login" in text or "password" in text:
        return {"category": "auth", "priority": "medium"}
    if "wifi" in text or "router" in text:
        return {"category": "network", "priority": "medium"}
    return {"category": "unknown", "priority": "review"}
