import re

def tokenize(text):
    return re.findall(r"\w+", text.lower())

def relevance_score(question, answer):
    q = set(tokenize(question))
    a = set(tokenize(answer))
    return len(q & a) / len(q) if q else 0.0

def groundedness_score(answer, context):
    a = tokenize(answer)
    c = set(tokenize(context))
    return sum(1 for t in a if t in c) / len(a) if a else 0.0

def evaluate(question, context, answer):
    relevance = relevance_score(question, answer)
    groundedness = groundedness_score(answer, context)

    issues = []
    if relevance < 0.2:
        issues.append("off-topic answer")
    if groundedness < 0.3:
        issues.append("possible hallucination")

    return {
        "relevance": round(relevance, 2),
        "groundedness": round(groundedness, 2),
        "issues": issues,
    }
