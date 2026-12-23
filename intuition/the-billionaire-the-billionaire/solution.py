def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    salaries.sort()
    index = len(salaries) // 2
    result = salaries[index]
    if len(salaries) % 2 == 0:
        result = (salaries[index] + salaries[index -1]) / 2
    return result
