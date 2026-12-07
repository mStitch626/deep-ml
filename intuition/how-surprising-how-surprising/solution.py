import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    return -1 * sum([pi*math.log(pi, 2) if pi > 0 else 0 for pi in chances])
