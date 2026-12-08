import numpy as np

def perplexity(chances):
    # chances: the chance the model gave each actual next word
    # return how confused it was, as "like choosing among k words"
    entrepy = -sum(np.log2(pi) for pi in chances) / len(chances)
    return 2**entrepy
