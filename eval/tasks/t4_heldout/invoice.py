from money import to_cents


def invoice_total(prices):
    """prices: list of decimal strings like '19.99'. Returns cents."""
    return sum(to_cents(p) for p in prices)
