# =========================================================================
# SMART BUDGET TRACKER
# Main Program
# =========================================================================


# Import required modules
from datetime import date

# Import database functions
from database import add_expense as save_expense
from database import get_category_id, add_category, get_users, fetch_expenses, get_budget_summary, update_budget, delete_expense as remove_expense


# =========================================================================
# SELECT USER
# =========================================================================

def select_user():

    print("\n-------- SELECT USER --------")

    # Fetch all registered users from the database
    users = get_users()

    if not users:
        print("No users found in the database.")
        return None

    # Display available users
    for index, user in enumerate(users, start=1):
        print(f"{index}. {user[1]}")

    # Ask the user to select a profile
    while True:
        try:
            choice = int(input("\nSelect your profile: "))

            if 1 <= choice <= len(users):

                selected_user = users[choice - 1]

                print(f"\nWelcome, {selected_user[1]}!\n")

                return selected_user[0]

            else:
                print("Invalid choice. Please select a number from the list.")

        except ValueError:
            print("Please enter a valid number.")


# Add a new expense
def add_expense(user_id):

    print("\n-------- ADD NEW EXPENSE ---------")

    # Get the expense amount
    while True:
        try:
            amount = float(input("Enter expense amount (Rs.): "))

            if amount <=0:
                print("Amount must be greater than zero")

            else:
                break

        except ValueError:
            print("Invalid amount! Please enter a number.")

    # Get the expense category
    while True:
        category = input("Enter expense category: ").strip()

        if category:
            break

        else:
            print("Category cannot be empty.")

    # Get the expense description
    while True:
        description = input("Enter expense description: ").strip()

        if description:
            break

        else:
            print("Description cannot be empty.")


    # Check whether the entered category exists in the database
    category_id = get_category_id(category)

    # If category does not exist, ask the user to add it
    if category_id is None:

        print("\nCategory not found!")

        choice = input("Would you like to add this category? (yes/no): ").strip().lower()

        if choice == "yes":
            category_id = add_category(category)

        else:
            print("Expense was not saved.")
            return

    # Check whether category was successfully retrieved or added
    if category_id is None:
        print("Unable to save expense.")
        return

    # Display the entered expense details
    print("\nExpense details:")
    print("Amount:", amount)
    print("Category:", category)
    print("Description:", description)

    # Get the current date
    expense_date = date.today()

    # Save the expense in the database
    save_expense(user_id, category_id, amount, expense_date, description)



# ========= VIEW ALL EXPENSES ==========

def view_expenses(user_id):

    print("\n-------- ALL EXPENSES ---------")

    # Fetch expense records for the selected user
    expenses = fetch_expenses(user_id)

    # Check whether the user has any expenses
    if not expenses:
        print("No expense records found.")
        return

    # Display all expense records
    for expense in expenses:

        print("\nTransaction ID:", expense[0])
        print("Category:", expense[1])
        print("Amount: Rs.", expense[2])
        print("Date:", expense[3])
        print("Description:", expense[4])
        print("----------------------------------")


# Delete an existing expense
def delete_user_expense(user_id):

    print("\n-------- DELETE EXPENSE --------")

    # Fetch expenses for the selected user
    expenses = fetch_expenses(user_id)

    if not expenses:
        print("No expenses available to delete.")
        return

    # Display available expenses
    for expense in expenses:
        print("\nTransaction ID:", expense[0])
        print("Category:", expense[1])
        print("Amount: Rs.", expense[2])
        print("Date:", expense[3])
        print("Description:", expense[4])

    # Ask for the transaction ID
    while True:
        try:
            transaction_id = int(input("\nEnter Transaction ID to delete: "))

            if transaction_id <= 0:
                print("Please enter a valid transaction ID.")
            else:
                break

        except ValueError:
            print("Please enter a numeric transaction ID.")

    # Ask for confirmation
    confirmation = input(
        "Are you sure you want to delete this expense? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":

        if remove_expense(transaction_id, user_id):
            print("Expense deleted successfully.")
        else:
            print("No matching expense found for your account.")

    elif confirmation == "no":
        print("Expense deletion cancelled.")

    else:
        print("Invalid choice. Deletion cancelled.")



# ========== VIEW MONTHLY BUDGET SUMMARY ============

def view_budget_summary(user_id):

    print("\n-------- MONTHLY BUDGET SUMMARY --------")

    # Fetch budget and expense details from the database
    summary = get_budget_summary(user_id)

    if summary is None:
        print("Unable to retrieve budget summary.")
        return

    monthly_budget, total_expenses = summary

    # Calculate the remaining budget
    remaining_budget = monthly_budget - total_expenses

    # Display budget details
    print("Monthly Budget: Rs.", monthly_budget)
    print("Total Expenses: Rs.", total_expenses)
    print("Remaining Budget: Rs.", remaining_budget)

    # Check whether the monthly budget has been exceeded
    if remaining_budget < 0:
        print("\nWarning: You have exceeded your monthly budget!")

    else:
        print("\nYou are within your monthly budget.")


# =========================================================================
# UPDATE MONTHLY BUDGET
# =========================================================================

def change_monthly_budget(user_id):

    print("\n-------- UPDATE MONTHLY BUDGET --------")

    # Ask the user to enter a new monthly budget
    while True:

        try:
            new_budget = float(input("Enter your new monthly budget (Rs.): "))

            # Check that the budget is greater than zero
            if new_budget <= 0:
                print("Budget must be greater than zero.")

            else:
                break

        except ValueError:
            print("Invalid amount! Please enter a number.")

    # Save the new budget in the database
    update_budget(user_id, new_budget)


# Display the main menu to the user
def display_menu():
    print("------ SMART BUDGET TRACKER ------")
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. View Budget Summary")
    print("4. Update Monthly Budget")
    print("5. Delete Expense")
    print("6. Exit")
    print("----------------------------------")


# =========================================================================
# START THE PROGRAM
# =========================================================================

# Select the active user before displaying the main menu
current_user_id = select_user()

# Stop the program if no user is selected
if current_user_id is None:
    print("Unable to start the program without a valid user.")
    raise SystemExit

# Main Program Loop
while True:

    # Display menu options
    display_menu()

    # Get the user's choice
    choice=input("\nEnter your choice: ")

    # Process the selected option
    if choice == "1":
        add_expense(current_user_id)

    elif choice == "2":
        view_expenses(current_user_id)

    elif choice == "3":
        view_budget_summary(current_user_id)

    elif choice == "4":
        change_monthly_budget(current_user_id)

    elif choice == "5":
        delete_user_expense(current_user_id)

    elif choice == "6":
        print("Thank you for using Smart Budget Tracker!")
        break
    
    else:
        print("\nInvalid choice. Please enter 1-4.")

    # Add spacing before displaying the menu again
    print()

