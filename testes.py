import pytest
from calculadora import somar, subtrair, multiplicar, dividir, modulo


def test_somar():
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0


def test_subtrair():
    assert subtrair(10, 4) == 6
    assert subtrair(0, 5) == -5


def test_multiplicar():
    assert multiplicar(3, 7) == 21
    assert multiplicar(0, 100) == 0


def test_dividir():
    assert dividir(10, 2) == 5.0
    assert dividir(7, 2) == 3.5


def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(5, 0)


def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(9, 3) == 0


def test_modulo_por_zero():
    with pytest.raises(ValueError):
        modulo(5, 0)
