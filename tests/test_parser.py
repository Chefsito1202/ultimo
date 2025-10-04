import pytest
from app.parser import parse_message

def test_parser_case1():
    text = """
Fecha:02/09/25
Cliente: Rocio
Producto: Vaso blanco 15
Cantidad: 5
Unidad: caja
Precio Unitario: 200
"""
    parsed = parse_message(text)
    assert len(parsed) == 1
    assert parsed[0]["product_name"] == "Vaso blanco 15"
    assert parsed[0]["quantity"] == 5
    assert parsed[0]["unit"] == "caja"
    assert parsed[0]["total_price"] == 1000

def test_parser_case2():
    text = """
Fecha:02/09/25
Cliente: Julio
Producto: 5 cajas Vaso cafe 12
Precio Unitario: 150
"""
    parsed = parse_message(text)
    assert parsed[0]["product_name"] == "Vaso cafe 12"
    assert parsed[0]["quantity"] == 5
    assert parsed[0]["unit"] == "cajas"
    assert parsed[0]["total_price"] == 750