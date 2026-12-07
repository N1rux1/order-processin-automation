"""
3 quintales dan 138.
10 libras dan 4.536 (con approx).
Una unidad con mayúsculas ("Quintal").
Una unidad con espacios sobrantes.
Una unidad desconocida lanza ValueError.
"""
import pytest
from processing.units import convert_to_kg

def test_convert_quintales():
    assert convert_to_kg(3, "quintales") == 138
def test_convert_pounds():
    assert convert_to_kg(10, "libras") == pytest.approx(4.536)
def test_uppercase_whitespaces():
    assert convert_to_kg(3, " Quintal ") == 138
def test_unknown_unit():
    with pytest.raises(ValueError):
        convert_to_kg(5, "fsddgf")


