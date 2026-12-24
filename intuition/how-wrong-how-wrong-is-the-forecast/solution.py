def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    wrong = 0 
    for i in range ( len(forecast)) : 
        wrong += (forecast[i] - actual[i]) ** 2 
    return (1/len(forecast)) * wrong 
