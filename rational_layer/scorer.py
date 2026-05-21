def score_response(response: str) -> int:
    score = 0
    if "because" in response.lower(): score += 2
    if "therefore" in response.lower(): score += 2
    if "if" in response.lower(): score += 2
    if "step" in response.lower(): score += 2   # reward step-by-step
    if "i was born" in response.lower(): score -= 3  # penalize biography drift
    if len(response.split()) < 120: score += 1  # reward conciseness
    return score
