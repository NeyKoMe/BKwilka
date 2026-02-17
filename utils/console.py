from colorama import Fore, init

init(autoreset=True)


def print_status(profit_percent: float):
    if profit_percent > 0:
        print(Fore.GREEN + f"\nВилка есть! Прибыль: {profit_percent:.2f}%")
    elif profit_percent == 0:
        print(Fore.YELLOW + "\nБезубыток (0%)")
    else:
        print(Fore.RED + f"\nВилки нет. Убыток: {profit_percent:.2f}%")