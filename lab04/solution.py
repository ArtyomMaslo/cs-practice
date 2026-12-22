def winner(names: list[str], scores: list[float]) -> str:
    best_i = 0
    for i in range(1, len(scores)):
        if scores[i] > scores[best_i]:
            best_i = i
    return names[best_i]
