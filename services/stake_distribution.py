def distribute_stakes(odds: list[float], total_stake: float):
    inverse_sum = sum(1 / k for k in odds)

    stakes = [
        total_stake * (1 / k) / inverse_sum
        for k in odds
    ]

    payout = stakes[0] * odds[0]

    return stakes, payout