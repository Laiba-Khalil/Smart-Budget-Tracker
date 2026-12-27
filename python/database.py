import mysql.connector
def create_connection():

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="my_sql_password",
            database="smart_expense_tracker"
        )
        if connection.is_connected():
            return connection
        
    except mysql.connector.Error as error:
        print("Connection Error:",error)
        return None


# ============ TO ADD AN EXPENSE ==============

def add_expense(user_id, category_id, amount, date, description):

    connection = create_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO transactions
        (user_id, category_id, amount, transaction_date, description)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (user_id, category_id, amount, date, description)

        cursor.execute(query, values)
        connection.commit()

        print("Expense added successfully!")

    except mysql.connector.Error as error:
        print("Error:", error)

    finally:
        if cursor is not None:
            cursor.close()
        connection.close()


# ============ GET CATEGORY ==============

def get_category_id(category_name):

    connection = create_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT category_id
        FROM categories
        WHERE category_name = %s
        """

        cursor.execute(query, (category_name,))
        result = cursor.fetchone()

        if result:
            return result[0]

        else:
            print("Category not found!")
            return None

    except mysql.connector.Error as error:
        print("Error:", error)
        return None

    finally:
        if cursor is not None:
            cursor.close()
        connection.close()


# ============ GET NEW CATEGORY ==============

def add_category(category_name):

    connection = create_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO categories (category_name)
        VALUES (%s)
        """

        cursor.execute(query, (category_name,))
        connection.commit()

        print("New category added successfully!")

    except mysql.connector.Error as error:
        print("Category Error:", error)

    finally:
        if cursor is not None:
            cursor.close()
        connection.close()

    return get_category_id(category_name)


# ============ FETCH ALL USERS ==============

def get_users():

    connection = create_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        # Retrieve all registered users
        query = "SELECT user_id, full_name FROM users"

        cursor.execute(query)

        users = cursor.fetchall()

        return users

    except mysql.connector.Error as error:
        print("Error fetching users:", error)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


# ============ FETCH ALL EXPENSES FOR A USER ==============

def fetch_expenses(user_id):

    connection = create_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        # Retrieve expenses along with their category names
        query = """
            SELECT
                t.transaction_id,
                c.category_name,
                t.amount,
                t.transaction_date,
                t.description
            FROM transactions t
            JOIN categories c
                ON t.category_id = c.category_id
            WHERE t.user_id = %s
            ORDER BY t.transaction_date DESC
        """

        cursor.execute(query, (user_id,))

        expenses = cursor.fetchall()

        return expenses

    except mysql.connector.Error as error:
        print("Error fetching expenses:", error)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


# ============ FETCH MONTHLY BUDGET SUMMARY ==============

def get_budget_summary(user_id):

    connection = create_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        # Retrieve the user's monthly budget
        budget_query = """
            SELECT monthly_budget
            FROM users
            WHERE user_id = %s
        """

        cursor.execute(budget_query, (user_id,))
        result = cursor.fetchone()

        if result is None:
            return None

        monthly_budget = result[0]

        # Calculate total expenses for the current month
        expense_query = """
            SELECT COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE user_id = %s
            AND MONTH(transaction_date) = MONTH(CURDATE())
            AND YEAR(transaction_date) = YEAR(CURDATE())
        """

        cursor.execute(expense_query, (user_id,))
        total_expenses = cursor.fetchone()[0]

        return monthly_budget, total_expenses

    except mysql.connector.Error as error:
        print("Error fetching budget summary:", error)
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


# ============ UPDATE MONTHLY BUDGET ==============

def update_budget(user_id, new_budget):

    connection = create_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        # Update the monthly budget for the selected user
        query = """
            UPDATE users
            SET monthly_budget = %s
            WHERE user_id = %s
        """

        cursor.execute(query, (new_budget, user_id))

        connection.commit()

        # Check whether the budget was updated
        if cursor.rowcount > 0:
            print("Monthly budget updated successfully!")
            return True

        else:
            print("Unable to update monthly budget.")
            return False

    except mysql.connector.Error as error:
        print("Error updating budget:", error)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


# ============ DELETE AN EXPENSE ==============

def delete_expense(transaction_id, user_id):

    connection = create_connection()

    if connection is None:
        return False

    cursor = connection.cursor()

    query = """
        DELETE FROM transactions
        WHERE transaction_id = %s AND user_id = %s
    """

    cursor.execute(query, (transaction_id, user_id))
    connection.commit()

    deleted = cursor.rowcount > 0

    cursor.close()
    connection.close()

    return deleted


# ============ FETCH EXPENSES CATEGORY-WISE FOR CHART ==============

def get_category_expenses(user_id):

    connection = create_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        # Retrieve total expenses for each category of the selected user
        query = """
            SELECT
                c.category_name,
                SUM(t.amount)
            FROM transactions t
            JOIN categories c
                ON t.category_id = c.category_id
            WHERE t.user_id = %s
            GROUP BY c.category_id, c.category_name
        """

        cursor.execute(query, (user_id,))

        # Fetch all category-wise expense records
        expenses = cursor.fetchall()

        return expenses

    except mysql.connector.Error as error:
        print("Error fetching category expenses:", error)
        return []

    finally:
        # Close cursor and database connection
        if cursor is not None:
            cursor.close()

        connection.close()


