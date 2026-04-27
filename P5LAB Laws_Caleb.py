#Caleb Laws
#4/26/2026/
#P5LAB- Change calculator
#This program will be able to calculate how much change you have after giving an amount to an amount owed.

import random

def disperse_change(change_owed):
    
    # If no change is owed
    if change_owed <= 0:
        print("No change is owed.")
        return

    # Convert change to the amount of cents
    total_cents = round(change_owed * 100)

    # Calculate individual integers
    dollars = total_cents // 100
    total_cents %= 100

    quarters = total_cents // 25
    total_cents %= 25

    dimes = total_cents // 10
    total_cents %= 10

    nickels = total_cents // 5
    total_cents %= 5

    pennies = total_cents

    # Display results if greater than 0
    if dollars > 0:
        print(f"{dollars} {'Dollar' if dollars == 1 else 'Dollars'}")
    if quarters > 0:
        print(f"{quarters} {'Quarter' if quarters == 1 else 'Quarters'}")
    if dimes > 0:
        print(f"{dimes} {'Dime' if dimes == 1 else 'Dimes'}")
    if nickels > 0:
        print(f"{nickels} {'Nickel' if nickels == 1 else 'Nickels'}")
    if pennies > 0:
        print(f"{pennies} {'Penny' if pennies == 1 else 'Pennies'}")


def main ():
# Generate random amount owed
    amount_owed = round(random.uniform(0.01, 100.00), 2)
    print(f"You owe: ${amount_owed:.2f}")

    # Prompt for cash input
    cash_input = float(input("How much cash will you put in the self-checkout? "))

    # Calculate change
    change = round(cash_input - amount_owed, 2)
    
    print(f"Change is: ${change:.2f}")
    print("-" * 20)

    # Breakdown the change
    disperse_change(change)

if __name__ == "__main__":
    
    main()