from random import choice
from typing import List, Dict

PROMPT_FRAGMENTS = {
    "intents": ["map", "summarize", "compare", "audit", "forecast"],
    "subjects": ["supply chain anomalies", "customer journeys", "experiment logs", "AI experiments", "open metrics"],
    "filters": ["rolling 30-day", "top decile", "geographic outliers", "lagging KPIs"],
    "styles": ["narrative note", "bullet plan", "dashboard hook", "storyboard sketch"],
}


def build_prompt(intents: List[str], subjects: List[str], filters: List[str], style: str) -> str:
    pieces = []
    if intents:
        pieces.append("Intent: " + ", ".join(intents))
    if subjects:
        pieces.append("Subject: " + ", ".join(subjects))
    if filters:
        pieces.append("Filters: " + ", ".join(filters))
    pieces.append(f"Style: {style}")
    return " | ".join(pieces)


def random_outline() -> Dict[str, str]:
    return {
        "intent": choice(PROMPT_FRAGMENTS["intents"]),
        "subject": choice(PROMPT_FRAGMENTS["subjects"]),
        "filter": choice(PROMPT_FRAGMENTS["filters"]),
        "style": choice(PROMPT_FRAGMENTS["styles"]),
    }
