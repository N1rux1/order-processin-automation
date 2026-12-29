from processing.order_schema import OrderItem
import pytest
from pydantic import ValidationError

def test_valid_data():
    item = OrderItem(text="a"*200,quantity=3, unit="sacos")
    assert item.unit == "sacos"
    assert item.text == "a"*200
    assert item.quantity == 3

def test_negative_quantity():
    with pytest.raises(ValidationError):
        OrderItem(text="a"*200,quantity=-3, unit="sacos")

def test_quantity_zero():
    with pytest.raises(ValidationError):
        OrderItem(text="a"*200,quantity=0, unit="sacos")

def test_text_too_large():
    with pytest.raises(ValidationError):
        OrderItem(text="a"*201,quantity=2, unit="sacos")
