import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain 9 numbers")

    matrix = np.array(list).reshape(3,3)
      
    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),  # mean of columns
            matrix.mean(axis=1).tolist(),  # mean of rows
            float(matrix.mean())           # mean of flattened matrix
        ],
        'variance': [
            matrix.var(axis=0).tolist(),   # variance of columns
            matrix.var(axis=1).tolist(),   # variance of rows
            float(matrix.var())            # variance of flattened matrix
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(),   # std dev of columns
            matrix.std(axis=1).tolist(),   # std dev of rows
            float(matrix.std())            # std dev of flattened matrix
        ],
        'max': [
            matrix.max(axis=0).tolist(),   # max of columns
            matrix.max(axis=1).tolist(),   # max of rows
            int(matrix.max())              # max of flattened matrix
        ],
        'min': [
            matrix.min(axis=0).tolist(),   # min of columns
            matrix.min(axis=1).tolist(),   # min of rows
            int(matrix.min())              # min of flattened matrix
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),   # sum of columns
            matrix.sum(axis=1).tolist(),   # sum of rows
            int(matrix.sum())              # sum of flattened matrix
        ]
    }
    
    return calculations