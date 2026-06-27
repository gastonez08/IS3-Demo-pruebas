import pytest

# Función del dominio (ejemplo: cálculo de precio con IVA)
def calcular_iva(precio_base, tasa=21):
    if precio_base < 0:
        raise ValueError("El precio no puede ser negativo")
    return precio_base * (1 + tasa / 100)

# Caso de prueba unitaria para verificar el camino feliz
def test_calcular_iva_exitoso():
    assert calcular_iva(100) == 121.0

# Caso de prueba unitaria para verificar manejo de excepciones (Caja blanca)
def test_calcular_iva_error_negativo():
    with pytest.raises(ValueError):
        calcular_iva(-50)