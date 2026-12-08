import numpy as np

def learning_rate_sweep(X: list, y: list, learning_rates: list, n_epochs: int) -> list:
    """
    Returns one pre-update MSE loss curve per learning rate.
    """
    X = np.asarray(X)
    y = np.asarray(y)

    result = []
    
    for lr in learning_rates:
        w = np.zeros(X.shape[1])
        losses = []    
        for i in range(n_epochs):
            out = X @ w
            loss = (out - y)**2
            losses.append(np.mean(loss))
            delta = X.T @ (out - y)
            w -= lr * (2/X.shape[0]) * delta
            
        result.append(losses)

    return result