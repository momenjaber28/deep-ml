import math

def chances(scores):
    # scores: one number per option, can be huge or very negative
    # return one chance per option, adding up to 1
    pass
    normalized_scores= [score-max(scores) for score in scores]
    
    scores_exp=[math.exp(score) for score in normalized_scores]
    result=[score_exp/ sum(scores_exp) for score_exp in scores_exp]
    return result
