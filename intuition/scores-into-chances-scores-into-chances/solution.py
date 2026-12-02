import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    return np.exp(scores)/ sum(np.exp(scores))
    pass
