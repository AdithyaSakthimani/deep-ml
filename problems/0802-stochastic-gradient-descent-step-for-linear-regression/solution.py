import numpy as np

def sgd_update(X: np.ndarray, y: np.ndarray, weights: np.ndarray, learning_rate: float, n_iter: int) -> list:
    """
    Perform n_iter steps of stochastic gradient descent on a linear regression
    model with MSE loss, cycling through samples in order.

    Returns the final weight vector as a Python list.
    """
    m , n = X.shape
    # weight shape has to be m , 1 
    for t in range (n_iter):
      it = t % m 
      grad = 2 * ((X[it] @ weights) - y[it]) * X[it]
      weights = weights - learning_rate * grad
    return weights
