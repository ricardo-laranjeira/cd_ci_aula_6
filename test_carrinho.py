from carrinho import calcular_total, aplicar_desconto


def test_calcular_total():
    assert calcular_total(10, 3) == 30

def test_aplicar_desconto():
    assert aplicar_desconto(100, 0.1) == 90

