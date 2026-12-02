def standard(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError('negative')
    if quantity >= 10:
        return price * quantity * 9 // 10
    return price * quantity

def express(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError('negative')
    if quantity >= 10:
        return price * quantity * 9 // 10 + 500
    return price * quantity + 500
