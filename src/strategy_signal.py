def prob_to_signal(prob: float, threshold_up: float = 0.55, threshold_down: float = 0.45) -> str:
    """
    Map predicted probability to signal:
      - prob >= threshold_up -> 'long'
      - prob <= threshold_down -> 'short'
      - otherwise -> 'neutral'
    """
    if prob >= threshold_up:
        return "long"
    elif prob <= threshold_down:
        return "short"
    else:
        return "neutral"