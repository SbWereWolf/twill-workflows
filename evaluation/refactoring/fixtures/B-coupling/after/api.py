from domain import total
from store import tax_rate

def invoice(cents):
    return total(cents, tax_rate())
