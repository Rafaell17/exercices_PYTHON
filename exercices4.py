def square(number):
    if number >= 1 and number <= 64:
        return 2 ** (number - 1)
    else:
        raise ValueError("Number must be between 1 and 64 inclusive.")    


def total():
    total_grains = 0
    for house in range(1, 65):
        total_grains += square(house)
    return total_grains
