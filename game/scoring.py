POINTS_PER_PAIR = {'easy': 100, 'medium': 150, 'hard': 200}
SECONDS_PER_PAIR = {'easy': 30, 'medium': 40, 'hard': 50}


def scoring(attempts, matched_pairs, seconds, total_pairs, level):
    mismatches = attempts - matched_pairs
    score = max(0, matched_pairs * POINTS_PER_PAIR[level] - mismatches * 10)

    if matched_pairs == total_pairs:      
        budget = total_pairs * SECONDS_PER_PAIR[level]
        score += max(0, budget - int(seconds))

    return score