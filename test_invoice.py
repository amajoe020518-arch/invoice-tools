from decimal import Decimal

from invoice import invoice_total

def test_total_with_vat():
    lines = [("19.99", 2), ("5.50", 3)]
    assert invoice_total(lines, "0.075") == Decimal("60.72")

def test_rounds_half_up():
    assert invoice_total([("0.10", 1)], "0.05") == Decimal("0.11")

def test_empty_invoice():
    assert invoice_total([], "0.075") == Decimal("0.00")