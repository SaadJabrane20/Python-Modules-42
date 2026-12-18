def rec(n: int) -> None:
    if n == 0:
        return
    rec(n - 1)
    print(f"Day {n}")


def ft_count_harvest_recursive() -> None:
    n = int(input("Days until harvest: "))
    rec(n)
    print("Harvest time!")
