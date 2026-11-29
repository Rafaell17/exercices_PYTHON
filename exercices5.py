number = int(input("Digite um número: "))

def is_armstrong_number(number):
    num_digits = len(str(number))
    total = sum(int(digit) ** num_digits for digit in str(number))
    return total == number

if is_armstrong_number(number):
    print(f"{number} é um número de Armstrong.")
else:
    print(f"{number} não é um número de Armstrong.")