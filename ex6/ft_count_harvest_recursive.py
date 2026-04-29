def ft_count_harvest_recursive() -> None:
    days: int = int(input("Days until harvest: "))
    ft_count_harvest_recursive_helper(days)
    print("Harvest time!")


def ft_count_harvest_recursive_helper(count: int) -> None:
    if count > 1:
        ft_count_harvest_recursive_helper(count - 1)
    print(f"Day {count}")
