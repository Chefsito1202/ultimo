import pytest

def convert_units(qty, from_unit, to_unit, ratio):
    """
    Ejemplo de conversión:
    ratio = número de to_unit por cada from_unit
    """
    if from_unit == to_unit:
        return qty
    elif from_unit == "caja" and to_unit == "unidad":
        return qty * ratio
    elif from_unit == "unidad" and to_unit == "caja":
        return qty / ratio
    else:
        raise ValueError("Unidad desconocida")

def test_conversion_caja_a_unidad():
    assert convert_units(5, "caja", "unidad", 1000) == 5000

def test_conversion_unidad_a_caja():
    assert convert_units(5000, "unidad", "caja", 1000) == 5