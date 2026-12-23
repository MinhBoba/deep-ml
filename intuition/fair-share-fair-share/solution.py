def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    result = float(sum(value for value in values)) / len(values)
    return result
