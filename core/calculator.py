def calculate_inverse_sum(odds: list[float]) -> float:
    return sum(1 / k for k in odds)

def calculate_profit_percent(inverse_sum: float) -> float:
    return (1 - inverse_sum) * 100

def is_arbitrage(inverse_sum: float) -> bool:
    return inverse_sum < 1

def required_odds_two_way(k1: float) -> float:
    return k1 / (k1 - 1)

def required_odds_three_way(k1: float, kx: float) -> float:
    return 1 / (1 - (1 / k1) - (1 / kx))