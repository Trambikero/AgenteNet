def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b


def modulo(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a % b


if __name__ == "__main__":
    print("Soma 3 + 4 =", somar(3, 4))
    print("Subtração 10 - 3 =", subtrair(10, 3))
    print("Multiplicação 6 × 7 =", multiplicar(6, 7))
    print("Divisão 20 / 4 =", dividir(20, 4))
    print("Módulo 10 % 3 =", modulo(10, 3))
