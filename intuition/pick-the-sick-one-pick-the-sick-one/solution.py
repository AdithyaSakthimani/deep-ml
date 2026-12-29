def ranking_score(scores, sick):
    positive = []
    negative = []

    for i in range(len(sick)):
        if sick[i] == 1:
            positive.append(scores[i])
        else:
            negative.append(scores[i])

    cnt = 0

    for p in positive:
        for n in negative:
            if p > n:
                cnt += 1
            elif p == n:
                cnt += 0.5

    return cnt / (len(positive) * len(negative))