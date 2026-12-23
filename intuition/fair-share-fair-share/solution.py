import numpy as np 
def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    nv = np.array(values)
    return np.mean(nv)
