def total(cents, tax):
    if cents < 0: raise ValueError('negative')
    return cents + cents * tax // 100
