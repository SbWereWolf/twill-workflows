import store

def total(cents):
    if cents < 0: raise ValueError('negative')
    return cents + cents * store._config['tax'] // 100
