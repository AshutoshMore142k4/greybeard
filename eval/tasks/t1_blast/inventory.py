from util import parse_qty


def restock(stock, delta_str):
    return stock + parse_qty(delta_str)
