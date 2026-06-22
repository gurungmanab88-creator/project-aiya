# rational_layer/scorer.py
def score_response(response: str) -> int:
    score = 0
    if "because" in response.lower(): score += 2
    if "therefore" in response.lower(): score += 2
    if "if" in response.lower(): score += 2
    if "step" in response.lower(): score += 2   # reward step-by-step
    if "i was born" in response.lower(): score -= 3  # penalize biography drift
    if len(response.split()) < 120: score += 1  # reward conciseness

     # Emotional warmth
    if "glad" in response.lower(): score += 2
    if "excited" in response.lower(): score += 2
    if "happy" in response.lower(): score += 2
    if "thank you" in response.lower(): score += 2
    if "nice" in response.lower(): score += 1   # reward casual friendliness
    
    return score

