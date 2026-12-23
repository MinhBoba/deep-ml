def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    product = 1
    for i in range(len(factors)):
        product *= factors[i]
    return product ** (1/ len(factors))
