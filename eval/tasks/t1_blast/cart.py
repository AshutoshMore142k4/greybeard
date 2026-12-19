from util import parse_qty


def cart_total(items):
    """items: list of (qty_string, unit_price)."""
    return sum(parse_qty(q) * p for q, p in items)
