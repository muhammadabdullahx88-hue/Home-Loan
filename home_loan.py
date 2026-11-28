
# Perth Home Loan Calculator
# This program helps customers calculate home loan repayments.
# Customers can select a loan amount and loan duration.
# The annual interest rate is fixed at 5%.
# All amounts are in Australian Dollars (AUD).
# This simple version keeps the program easy to understand while using OOP principles.

from abc import ABC, abstractmethod
import math


# STEP 1: CREATE A SIMPLE OOP BASE CLASS

class LoanCalculator(ABC):
    # Encapsulation: private attributes with controlled access
    def __init__(self, loan_amount, years, interest_rate=5.0):
        self._loan_amount = loan_amount
        self._years = years
        self._interest_rate = interest_rate

    @property
    def loan_amount(self):
        return self._loan_amount

    @property
    def years(self):
        return self._years

    @property
    def interest_rate(self):
        return self._interest_rate

    @property
    def monthly_rate(self):
        return self._interest_rate / 100 / 12

    @property
    def months(self):
        return self._years * 12

    # Abstraction: the base class defines a common method
    @abstractmethod
    def get_loan_name(self):
        pass

    # Polymorphism: different classes can override this method
    @abstractmethod
    def calculate_payment(self):
        pass

    def calculate_total_payment(self):
        return self.calculate_payment() * self.months

    def calculate_total_interest(self):
        return self.calculate_total_payment() - self._loan_amount

    def display_summary(self):
        print("\n========== LOAN SUMMARY ==========")
        print(f"Loan Type: {self.get_loan_name()}")
        print(f"Loan Amount (AUD): A${self._loan_amount:,.2f}")
        print(f"Fixed Annual Interest Rate: {self._interest_rate}%")
        print(f"Loan Duration: {self._years} Years")
        print(f"Monthly Payment: A${self.calculate_payment():,.2f}")
        print(f"Total Interest: A${self.calculate_total_interest():,.2f}")
        print(f"Total Repayment: A${self.calculate_total_payment():,.2f}")
        print("==================================")


class PerthHomeLoan(LoanCalculator):
    # Inheritance: this class inherits from LoanCalculator
    def get_loan_name(self):
        return "Perth Home Loan"

    def calculate_payment(self):
        # Monthly repayment formula using principal and interest
        if self.monthly_rate == 0:
            return self._loan_amount / self.months

        return (
            self._loan_amount * self.monthly_rate *
            (1 + self.monthly_rate) ** self.months
        ) / ((1 + self.monthly_rate) ** self.months - 1)


# STEP 2: SELECT LOAN AMOUNT

def get_loan_amount():
    # Display available loan amounts
    print("\nSelect Loan Amount (AUD):")
    print("1. $100,000")
    print("2. $200,000")
    print("3. $300,000")
    print("4. $400,000")
    print("5. $500,000")
    print("6. Custom Loan Amount")

    # Ask the customer to select an option
    choice = input("Enter your choice (1-6): ")

    # Store predefined loan amounts
    amounts = {
        "1": 100000,
        "2": 200000,
        "3": 300000,
        "4": 400000,
        "5": 500000
    }

    # Check if a predefined amount was selected
    if choice in amounts:
        selected_amount = amounts[choice]
        # Confirm the selected loan amount before continuing.
        print(f"AUD {selected_amount:,.0f} selected")
        return selected_amount

    # Allow the customer to enter a custom loan amount
    if choice == "6":
        try:
            loan_amount = float(input("Enter your custom loan amount (AUD): $"))

            # Custom amounts must be between $50,000 and $1,000,000, inclusive.
            if not math.isfinite(loan_amount) or not 50000 <= loan_amount <= 1000000:
                print("Custom loan amount must be between $50,000 and $1,000,000!")
                raise SystemExit

            # Confirm the custom loan amount before continuing.
            print(f"AUD {loan_amount:,.2f} selected")
            return loan_amount

        except ValueError:
            print("Invalid amount! Please enter numbers only.")
            raise SystemExit

    # Stop the program if an invalid option is selected
    print("Invalid choice! Please select an option from 1 to 6.")
    raise SystemExit


# STEP 3: SELECT LOAN DURATION

def get_loan_years():
    # Display available loan repayment periods
    print("\nSelect Loan Duration:")
    print("1. 5 Years")
    print("2. 10 Years")
    print("3. 15 Years")
    print("4. 20 Years")
    print("5. 25 Years")
    print("6. 30 Years")
    print("7. Custom Duration")
    print("8. Back to Loan Amount")

    # Store predefined loan durations
    durations = {
        "1": 5,
        "2": 10,
        "3": 15,
        "4": 20,
        "5": 25,
        "6": 30
    }

    # Ask the customer to select a loan duration
    duration = input("Enter your choice (1-8): ")

    # Return to the loan amount menu when the back option is selected.
    if duration == "8":
        print("Returning to loan amount selection...")
        return None

    # Check if a predefined duration was selected
    if duration in durations:
        selected_years = durations[duration]
        # Confirm the selected loan duration before continuing.
        print(f"{selected_years} years selected")
        return selected_years

    # Allow the customer to enter a custom duration
    if duration == "7":
        try:
            years = int(input("Enter your custom loan duration (Years): "))

            # Check that the duration is between 1 and 30 years
            if years < 1 or years > 30:
                print("Loan duration must be between 1 and 30 years!")
                raise SystemExit

            # Confirm the custom loan duration before continuing.
            print(f"{years} years selected")
            return years

        except ValueError:
            print("Invalid duration! Please enter whole numbers only.")
            raise SystemExit

    # Stop the program if an invalid option is selected
    print("Invalid choice! Please select an option from 1 to 8.")
    raise SystemExit


# STEP 4: RUN THE PROGRAM

# Display welcome message
print("Welcome to Perth Home Loan Calculator")

# Let the customer return to loan amount selection from the duration menu.
while True:
    loan_amount = get_loan_amount()
    years = get_loan_years()
    if years is not None:
        break

# Create a loan object using OOP
loan = PerthHomeLoan(loan_amount, years, 5.0)

# Display the selected loan amount
print(f"\nYour selected loan amount is: A${loan_amount:,.2f}")
print("Our home loans have a fixed annual interest rate of 5%.")

# Display final loan details
loan.display_summary()

# Display thank you message
print("\nThank you for using Perth Home Loan Calculator!")

# End of program
