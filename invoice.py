from decimal import Decimal, ROUND_HALF_UP

def invoice_total(lines, vat_rate):
    subtotal = sum(Decimal(price) * qty for price, qty in lines)
    total = subtotal * (1 + Decimal(vat_rate))
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)