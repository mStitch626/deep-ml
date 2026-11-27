def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    r = []
    for ai in a:
        if len(ai) != len(b):
            return -1
        r.append(sum([ei* bi for ei,bi in zip(ai, b)])) 
    return r
        