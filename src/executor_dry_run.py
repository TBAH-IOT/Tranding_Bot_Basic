from utils_logger import info

def execute_dry(symbol: str, side: str, size: float, price: float = None):
    """
    Simple dry-run executor: prints what would be done.
    size is in asset units (e.g., BTC)
    """
    info(f"[DRY RUN] ORDER -> {side.upper()} {size:.6f} {symbol} @ price={price}")
    return {
        "status": "dry",
        "side": side,
        "size": size,
        "price": price
    }