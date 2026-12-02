def _base_total(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError('negative')
    total = price * quantity
    return total * 9 // 10 if quantity >= 10 else total

def standard(price, quantity):
    return _base_total(price, quantity)

def express(price, quantity):
    return _base_total(price, quantity) + 500
