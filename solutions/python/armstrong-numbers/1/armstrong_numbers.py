def is_armstrong_number(number):
    num_digits = len(str(number))
    total = sum(int(digit) ** num_digits for digit in str(number))
    return total == number