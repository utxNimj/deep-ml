def area_change(matrix):
    import numpy as np
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c],
    # the up arrow on [b, d]
    # return how many times areas get bigger (negative if flipped over)
    matrix = np.array(matrix)

    across = matrix[:,0]
    up = matrix[:,1]

    out = np.cross(across,up)

    return out
