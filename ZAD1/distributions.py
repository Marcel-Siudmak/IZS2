import math
import random

from settings import CAUCHY_X0, CAUCHY_GAMMA, BERNOULLI_P


def main():
    print(random_in_cauchy_distribution())
    print(random_in_bernoulli_distribution())


"""
CAUCHY DISTRIBUTION MASS FUNCTION
"""
def random_in_cauchy_distribution(x0=CAUCHY_X0, gamma=CAUCHY_GAMMA):
    return x0 + gamma * math.tan(math.pi * (random.random() - 0.5))


"""
BERNOULLI DISTRIBUTION MASS FUNCTION
P(X = k) = p^k * (1-p)^(1-k)
"""
def random_in_bernoulli_distribution(p=BERNOULLI_P):
    return 1 if random.random() < p else 0


if __name__ == "__main__":
    main()