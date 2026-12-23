import collections
from statistics import median
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    mn = median(values)
    print(mn)
    print("values givven is : " , values)
    mp = collections.Counter(values)
    return (sum((x - mn) ** 2 for x in values) / len(values)) ** 0.5
