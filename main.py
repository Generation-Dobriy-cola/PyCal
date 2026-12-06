def plus(num1, num2):
    return num1 + num2

def minus(num1, num2):
    return num1 - num2

def multy(num1, num2):
    return num1 * num2

def division(num1, num2):
    if num2 == 0:
        raise ValueError("Число не может быть отрицательным")
    return num1 / num2
