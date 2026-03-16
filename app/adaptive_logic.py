def adjust_difficulty(current_difficulty, is_correct):
    difficulties = ['easy', 'medium', 'hard']
    idx = difficulties.index(current_difficulty)
    if is_correct:
        idx = min(idx + 1, len(difficulties) - 1)
    else:
        idx = max(idx - 1, 0)
    return difficulties[idx]