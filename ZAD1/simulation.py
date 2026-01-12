from distributions import random_in_cauchy_distribution, random_in_bernoulli_distribution


def run_cauchy_simulation(N, x0=None, gamma=None):
    if x0 is not None and gamma is not None:
        return [random_in_cauchy_distribution(x0, gamma) for _ in range(N)]
    return [random_in_cauchy_distribution() for _ in range(N)]

def run_bernoulli_simulation(N, p=None):
    if p is not None:
        return [random_in_bernoulli_distribution(p) for _ in range(N)]
    return [random_in_bernoulli_distribution() for _ in range(N)]

def CTG_Cauchy(N, M):
    return [sum(run_cauchy_simulation(N)) / N for _ in range(M)]

def CTG_Bernoulli(N, M):
    return [sum(run_bernoulli_simulation(N)) / N for _ in range(M)]
