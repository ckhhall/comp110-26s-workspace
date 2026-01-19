"""Quantify the amount of tea bags needed"""

__author__: str = "730879241"

"""Calculate number of tea bags, treats, and cost needed for a tea party based on number of guests"""


def main_planner(guests: int) -> None:
    """Show main points in program"""
    print("A Cozy Tea Party for", guests, "People!")
    print("Tea Bags:", tea_bags(guests))
    print("Treats:", treats(guests))
    print("Cost: $" + str(cost(tea_bags(guests), treats(guests))))


def tea_bags(people: int) -> int:
    """Put amount of tea bags to amount of people"""
    # Each person will drink two cups, so I need two tea bags for each
    return people * 2
    # parenthesis like adding variable via equal sign


def treats(people: int) -> int:
    """calculate number of treats needed"""
    # Each will want 1.5 times amount of each tea, ie. 3 per 2 tea bags
    return int(tea_bags(people=people) * 1.5)
    # parenthesis like adding variable via equal sign


def cost(tea_count: int, treat_count: int) -> float:
    """Define price for each tea or treat"""
    # Each tea bag is 0.50, and each treat is 0.75
    return tea_count * 0.50 + treat_count * 0.75
    # new variables help (and must be float) define cost values per item (tea or treat)


if __name__ == "__main__":
    main_planner(guests=int(input("How many guests are attending your tea party?")))
