import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    b , n = X.shape
    if method == 'batch' : 
        for _ in range ( n_epochs ) : 
            g = (2 / b) * ( X.T @ ( X @ weights  - y) ) 
            weights = weights - (learning_rate * g)
    elif method == 'stochastic' : 
        for _ in range ( n_epochs) : 
            for i in range ( b ) : 
                bX = X[i]
                by = y[i]
                dw = ( 2 ) * (( ( bX @ weights  ) - by)) * bX.T
                weights = weights - ( learning_rate * dw )      
    else : 
        for _ in range ( n_epochs) : 
            for i in range ( 0 , b , batch_size ) : 
                bX = X[i : i + batch_size]
                by = y[i : i + batch_size]
                m = len(bX)
                dw = (2 / m) * (bX.T @ (bX @ weights - by))
                weights = weights - learning_rate * dw
    return weights

