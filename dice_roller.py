import random


# Available dice
DICE_TYPES = [4, 6, 8, 10, 12, 20, 100]

# Stores all previous rolls
roll_history = []


def show_title():
    print("\n" + "=" * 45)
    print("🎲 DICE ROLLER 🎲")
    print("=" * 45)


def show_menu():
    print("\nChoose an option:")
    print("1. Roll dice")
    print("2. Quick roll D20")
    print("3. Show roll history")
    print("4. Clear roll history")
    print("5. Show statistics")
    print("0. Exit")


def get_number(prompt, minimum=None, maximum=None):
    """
    Gets a valid integer from the user.
    """

    while True:
        try:
            number = int(input(prompt))

            if minimum is not None and number < minimum:
                print(f"❌ Number must be at least {minimum}.")
                continue

            if maximum is not None and number > maximum:
                print(f"❌ Number cannot be greater than {maximum}.")
                continue

            return number

        except ValueError:
            print("❌ Please enter a valid number.")


def choose_dice():
    """
    Lets the user choose a dice type.
    """

    print("\nAvailable dice:")

    for dice in DICE_TYPES:
        print(f"D{dice}", end="  ")

    print()

    while True:
        dice = get_number("Choose dice type: D")

        if dice in DICE_TYPES:
            return dice

        print("❌ Unsupported dice type.")
        print("Available:", ", ".join(f"D{dice}" for dice in DICE_TYPES))


def roll_dice(dice_sides, amount):
    """
    Rolls the selected dice a given number of times.
    """

    results = []

    for _ in range(amount):
        roll = random.randint(1, dice_sides)
        results.append(roll)

    return results


def display_roll_results(dice_sides, results):
    """
    Displays results and basic statistics.
    """

    total = sum(results)
    highest = max(results)
    lowest = min(results)
    average = total / len(results)

    print("\n" + "-" * 45)
    print(f"🎲 Rolling {len(results)} × D{dice_sides}")
    print("-" * 45)

    print("Results:", ", ".join(str(result) for result in results))
    print(f"➕ Total:   {total}")
    print(f"⬆ Highest: {highest}")
    print(f"⬇ Lowest:  {lowest}")
    print(f"📊 Average: {average:.2f}")

    if dice_sides == 20:
        for result in results:
            if result == 20:
                print("🔥 NATURAL 20!")
            elif result == 1:
                print("💀 CRITICAL FAIL!")


def save_roll(dice_sides, results):
    """
    Saves roll information to history.
    """

    roll_data = {
        "dice": dice_sides,
        "amount": len(results),
        "results": results,
        "total": sum(results)
    }

    roll_history.append(roll_data)


def normal_roll():
    """
    Handles a normal dice roll.
    """

    print("\n🎲 NEW ROLL")

    dice_sides = choose_dice()

    amount = get_number(
        "How many dice do you want to roll? ",
        minimum=1,
        maximum=100
    )

    results = roll_dice(dice_sides, amount)

    display_roll_results(dice_sides, results)

    save_roll(dice_sides, results)


def quick_d20():
    """
    Quickly rolls one D20.
    """

    print("\n⚡ QUICK D20")

    results = roll_dice(20, 1)

    display_roll_results(20, results)

    save_roll(20, results)


def show_history():
    """
    Displays all previous rolls.
    """

    print("\n📜 ROLL HISTORY")
    print("-" * 45)

    if not roll_history:
        print("No rolls yet.")
        return

    for index, roll in enumerate(roll_history, start=1):

        results_text = ", ".join(
            str(result) for result in roll["results"]
        )

        print(
            f"{index}. "
            f"{roll['amount']} × D{roll['dice']} "
            f"→ [{results_text}] "
            f"Total: {roll['total']}"
        )


def clear_history():
    """
    Removes all rolls from history.
    """

    if not roll_history:
        print("\n📭 History is already empty.")
        return

    confirmation = input(
        "\nAre you sure you want to clear the history? (y/n): "
    ).lower()

    if confirmation == "y":
        roll_history.clear()
        print("🗑 Roll history cleared.")

    else:
        print("History was not cleared.")


def show_statistics():
    """
    Shows statistics from all rolls in the current session.
    """

    print("\n📊 SESSION STATISTICS")
    print("-" * 45)

    if not roll_history:
        print("No statistics available yet.")
        return

    all_results = []

    for roll in roll_history:
        all_results.extend(roll["results"])

    total_dice = len(all_results)
    total_value = sum(all_results)
    highest = max(all_results)
    lowest = min(all_results)
    average = total_value / total_dice

    print(f"Roll actions:      {len(roll_history)}")
    print(f"Total dice rolled: {total_dice}")
    print(f"Total value:       {total_value}")
    print(f"Highest roll:      {highest}")
    print(f"Lowest roll:       {lowest}")
    print(f"Average roll:      {average:.2f}")


def main():
    """
    Main application loop.
    """

    show_title()

    while True:

        show_menu()

        choice = input("\nYour choice: ").strip()

        if choice == "1":
            normal_roll()

        elif choice == "2":
            quick_d20()

        elif choice == "3":
            show_history()

        elif choice == "4":
            clear_history()

        elif choice == "5":
            show_statistics()

        elif choice == "0":
            print("\n🎲 Thanks for using Dice Roller!")
            print("Bye! 👋")
            break

        else:
            print("\n❌ Invalid option. Choose 0-5.")


if __name__ == "__main__":
    main()