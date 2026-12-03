def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)

    error = 0

    for a, f in zip(actual, forecast):
        error += abs(a - f)**2

    return error / len(actual)
    pass
