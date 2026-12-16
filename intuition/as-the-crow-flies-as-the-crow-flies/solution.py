import numpy as np

def distance(a, b):
    a = np.array(a)
    b = np.array(b)
    c = a-b

    c = c**2

    return np.sqrt(np.sum(c))



    
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    
