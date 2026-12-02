def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade

    # normalize the weights:
    sum_weights= sum(weights)
    normed_weights= [weight/sum_weights for weight in weights]
    weighted_avg=[]
    # finding weighted average score
    for i in range(len(normed_weights)):
        weighted_avg.append(scores[i]*normed_weights[i])

    return sum(weighted_avg) 
    pass
