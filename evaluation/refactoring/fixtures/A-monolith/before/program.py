import json
import sys

def run(args):
    if len(args) != 2:
        return 2, '', 'usage: quote PRICE QUANTITY\n'
    try:
        price = int(args[0])
        quantity = int(args[1])
    except ValueError:
        return 2, '', 'error: integers required\n'
    if price < 0 or quantity < 0:
        return 2, '', 'error: negative value\n'
    if quantity >= 10:
        total = price * quantity * 9 // 10
    else:
        total = price * quantity
    text = json.dumps({'total': total}, sort_keys=True) + '\n'
    return 0, text, ''

if __name__ == '__main__':
    code, out, err = run(sys.argv[1:])
    sys.stdout.write(out)
    sys.stderr.write(err)
    raise SystemExit(code)
