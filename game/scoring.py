def scoring(attempts,matched_pairs,seconds):
    mismatches=attempts-matched_pairs
    score = max(0, 100 * matched_pairs - 10 * mismatches - int(seconds))
    return score