from core.calculator import (
    calculate_inverse_sum,
    calculate_profit_percent,
    is_arbitrage,
    required_odds_two_way,
    required_odds_three_way,
)

from services.stake_distribution import distribute_stakes
from utils.console import print_status


def two_way_arb():
    print("\n=== Два исхода ===")

    k1 = float(input("Введите коэффициент K1: "))
    k2 = float(input("Введите коэффициент K2: "))
    total_stake = float(input("Введите общую сумму ставки: "))

    if k1 <= 1 or k2 <= 1:
        print("❌ Коэффициенты должны быть больше 1")
        return

    odds = [k1, k2]

    inv_sum = calculate_inverse_sum(odds)
    profit = calculate_profit_percent(inv_sum)

    print(f"\nСумма обратных коэффициентов: {inv_sum:.5f}")
    print_status(profit)

    if is_arbitrage(inv_sum):
        stakes, payout = distribute_stakes(odds, total_stake)

        print(f"\nПоставить на K1: {stakes[0]:.2f}")
        print(f"Поставить на K2: {stakes[1]:.2f}")
        print(f"Гарантированная выплата: {payout:.2f}")
        print(f"Чистая прибыль: {payout - total_stake:.2f}")

    needed_k2 = required_odds_two_way(k1)
    print(f"\nМинимальный K2 для безубытка: {needed_k2:.4f}")


def three_way_arb():
    print("\n=== Три исхода (1X2) ===")

    k1 = float(input("Введите коэффициент K1 (победа 1): "))
    kx = float(input("Введите коэффициент KX (ничья): "))
    k2 = float(input("Введите коэффициент K2 (победа 2): "))
    total_stake = float(input("Введите общую сумму ставки: "))

    odds = [k1, kx, k2]

    inv_sum = calculate_inverse_sum(odds)
    profit = calculate_profit_percent(inv_sum)

    print(f"\nСумма обратных коэффициентов: {inv_sum:.5f}")
    print_status(profit)

    if is_arbitrage(inv_sum):
        stakes, payout = distribute_stakes(odds, total_stake)

        print(f"\nПоставить на K1: {stakes[0]:.2f}")
        print(f"Поставить на KX: {stakes[1]:.2f}")
        print(f"Поставить на K2: {stakes[2]:.2f}")
        print(f"Гарантированная выплата: {payout:.2f}")
        print(f"Чистая прибыль: {payout - total_stake:.2f}")

    needed_k2 = required_odds_three_way(k1, kx)
    print(f"\nМинимальный K2 для прибыли: {needed_k2:.4f}")


def main():
    while True:
        print("\nВыберите режим:")
        print("1 — Два исхода")
        print("2 — Три исхода")
        print("0 — Выход")

        choice = input("Ваш выбор: ")

        if choice == "1":
            two_way_arb()
        elif choice == "2":
            three_way_arb()
        elif choice == "0":
            break
        else:
            print("Неверный выбор.")


if __name__ == "__main__":
    main()