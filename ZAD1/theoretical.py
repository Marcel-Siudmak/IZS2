import math

# Teoretyczna funkcja masy prawdopodobieństwa dla Bernoulliego
def bernoulli_pmf(k, p=0.5):
    if k == 1: return p
    if k == 0: return 1-p
    return 0

# Teoretyczna funkcja gęstości prawdopodobieństwa dla Cauchy'ego
def cauchy_pdf(x, x0=0, gamma=1):
    return 1 / (math.pi * gamma * (1 + ((x - x0) / gamma)**2))
