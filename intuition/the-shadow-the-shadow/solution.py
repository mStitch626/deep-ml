import math
def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    a_d_dot = sum([ai*bi for ai,bi in zip(arrow, direction)])
    d_d_dot = sum([bi*bi for bi in direction])

    shdow = [(a_d_dot / d_d_dot) * ai for ai in direction]

    size = math.sqrt(sum(ai ** 2 for ai in shdow))

    if a_d_dot < 0:
        size *= -1
    return size

