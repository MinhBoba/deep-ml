def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    residual = []
    for i in range(len(forecast)):
        error = actual[i] - forecast[i]
        residual.append(error**2)
    return float(sum(abs(value) for value in residual)) / len(actual)