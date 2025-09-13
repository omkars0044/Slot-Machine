import random

# Constants (fixed values for the game)
MAX_LINE = 3       # Maximum number of lines allowed for betting
MAX_BET = 100      # Maximum bet allowed
MIN_BET = 1        # Minimum bet allowed

ROWS = 3           # Number of rows in slot machine
COLS = 3           # Number of columns in slot machine

# Symbols and their count (the more count, the higher chance of appearing)
symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

# Symbol values (used for winnings calculation)
symbol_values = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

# Function to check winnings
def check_winnings(columns, lines, bet, values):
    winnings = 0
    winnings_lines = []

    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            if column[line] != symbol:
                break
        else:
            winnings += values[symbol] * bet
            winnings_lines.append(line + 1)

    return winnings, winnings_lines


# Function to generate random slot machine spin
def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, count in symbols.items():
        all_symbols.extend([symbol] * count)

    columns = []
    for _ in range(cols):
        current_symbols = all_symbols[:]
        column = []
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)

    return columns


# Function to print slot machine grid with dividers
def print_slot_machine(columns):
    print("\n===== 🎰 SLOT MACHINE 🎰 =====")
    for row in range(len(columns[0])):
        row_symbols = []
        for column in columns:
            row_symbols.append(column[row])
        print(" | ".join(row_symbols))
    print("=============================\n")


# Function to deposit money into balance
def deposit():
    while True:
        amount = input("💵 How much money you want to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                return amount
            else:
                print("⚠️ Amount must be greater than 0.")
        else:
            print("⚠️ Please enter a valid number.")


# Function to get number of lines for betting
def get_number_of_lines():
    while True:
        lines = input(f"🎲 Enter the number of lines to bet on (1-{MAX_LINE}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINE:
                return lines
            else:
                print("⚠️ Enter valid number of lines.")
        else:
            print("⚠️ Please enter a valid number.")


# Function to get bet amount
def get_bet():
    while True:
        amount = input("💸 What would you like to bet? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                return amount
            else:
                print(f"⚠️ Bet must be between ${MIN_BET} - ${MAX_BET}.")
        else:
            print("⚠️ Please enter a valid number.")


def spin(balance):
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance:
            print(f"❌ Not enough balance! Your balance: ${balance}")
        else:
            break

    print(f"\n✅ You are betting ${bet} on {lines} line(s). Total bet = ${total_bet}\n")

    slot = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slot)

    winnings, winning_lines = check_winnings(slot, lines, bet, symbol_values)
    print(f"🏆 You won ${winnings}!")

    if winning_lines:
        print("✨ Winning lines:", *winning_lines)
    else:
        print("😢 No winning lines this time.")

    return winnings - total_bet


# Main function (game loop)
def main():
    print("🎰 WELCOME TO THE SLOT MACHINE 🎰\n")
    while True:
        balance = deposit()
        while True:
            print(f"\n💰 Current Balance: ${balance}")
            if balance <= 0:
                print("🚫 You are out of money!")
                choice = input("Do you want to deposit again? (Y/N): ")
                if choice.upper() == "Y":
                    balance = deposit()
                else:
                    print("👋 Thanks for playing!")
                    return

            choice = input("Press ENTER to spin (Q to Quit): ")
            if choice.upper() == "Q":
                print("👋 Thanks for playing!")
                return

            balance += spin(balance)
            print(f"💵 Balance left: ${balance}")


main()
