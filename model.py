from sklearn.linear_model import LinearRegression

import numpy as np

## training
def train():
    ## y=2x+3
    # Data creation 
    X= np.array([[1], [2], [3], [4], [5]])
    Y= np.array([5, 7, 9, 11, 13])

    model = LinearRegression()
    model.fit(X, Y)

    return model