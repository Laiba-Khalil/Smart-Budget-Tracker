import matplotlib.pyplot as plt
from database import get_category_expenses, get_users

#function to display expenses of user acc to category

def show_expense_chart(user_ID):

    # Set a default username in case the user's name is not found
    user_name = f"User {user_ID}"

    #fetching the selected user's name from the database
    users = get_users()

    if users:
        for records in users:
            if records[0] == user_ID:
                user_name = records[1]
                break
    
    # Fetch category-wise expense data for the selected user
    budget_summary = get_category_expenses(user_ID)

    # exit if no expense data avalaible
    if not budget_summary:
        print("No expense record is add for this user")
        return
    category=[]
    expenses=[]

    #dividing data in x-axis and y-axis
    for data in budget_summary:
        category.append(str(data[0]))
        expenses.append(float(data[-1]))

    #No chart will show if total spending zero
    if sum(expenses)== 0:
        print("Right now ALL expenses is zero, enjoy weekend in an expensive restraunt")
        return

    #get all required data now plotting bar chart
    plt.bar(category, expenses, color="purple")
    plt.title(f"Total Expense of {user_name}")
    plt.xlabel("Expense Category")
    plt.ylabel("Amount (Rs.)")
    plt.show()
    
