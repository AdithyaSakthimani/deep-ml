import numpy as np 
def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    nys = np.array(ys)
    slope = 1 
    for i in range ( 1000 ) :
        dw = 0  
        n = len(ys)
        for j in range ( len ( ys )) : 
            dw +=  ( ( 2 / n ) * (( (slope * xs[j]) - ys[j] ) * xs[j] ) ) 
        slope = slope - (0.01 * dw )
    return slope 
    
