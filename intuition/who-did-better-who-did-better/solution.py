import numpy as np 
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    ncl = np.array(class_scores)
    std = np.std(ncl)
    return (score - sum(class_scores) / len(class_scores) ) / std
