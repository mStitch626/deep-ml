import numpy as np
def settle(rule, start):
    # rule: 2x2 (a numpy array); next year's pond is rule @ pond, a pond being [tadpoles, frogs]
    # start: this year's [tadpoles, frogs] (a numpy array)
    # return mix, growth: the [tadpole share, frog share] it settles on (adding to 1), and its growth per year
    old_tadpole = round(start[0] / sum(start), 3)
    growth = 0
    new_tadpole = start
    while True:
        new_start = rule @ start
        new_tadpole = round(new_start[0] / sum(new_start), 3)
        growth = round(sum(new_start) / sum(start), 2)
        start = new_start
        if old_tadpole == new_tadpole:
            break
        else:
            old_tadpole = new_tadpole
                
    new_start = new_start / sum(new_start)

    return new_start, growth


