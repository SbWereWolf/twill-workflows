import json
import sys

def quote_total(price, quantity):
    """Pure domain rule; validation remains in the public adapter."""
    if price < 0 or quantity < 0:
        raise ValueError('negative value')
    amount = price * quantity
    return amount * 9 // 10 if quantity >= 10 else amount

def parse_operands(args):
    if len(args) != 2:
        raise ValueError('usage: quote PRICE QUANTITY')
    try:
        return int(args[0]), int(args[1])
    except ValueError:
        raise ValueError('error: integers required') from None

def run(args):
    try:
        price, quantity = parse_operands(args)
        total = quote_total(price, quantity)
    except ValueError as exc:
        message = str(exc)
        return 2, '', ('error: ' if message == 'negative value' else '') + message + '\n'
    return 0, json.dumps({'total': total}, sort_keys=True) + '\n', ''

if __name__ == '__main__':
    code, out, err = run(sys.argv[1:])
    sys.stdout.write(out)
    sys.stderr.write(err)
    raise SystemExit(code)
