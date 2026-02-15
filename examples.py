"""
Choosing the Right Python Data Structure
Practical Examples for Beginners

This file demonstrates:
- Lists
- Tuples
- Sets
- Dictionaries
- A simple decision guide function

Author: Your Name
"""

# -----------------------------------------
# LISTS — Dynamic and Ordered
# -----------------------------------------

print("----- LIST EXAMPLES -----")

# Example 1: Shopping Cart
shopping_cart = ["Laptop", "Mouse", "Keyboard"]

# Add item
shopping_cart.append("Headphones")

# Remove item
shopping_cart.remove("Mouse")

print("Updated Shopping Cart:", shopping_cart)

# Example 2: Student Marks
marks = [85, 90, 78, 92]
marks.append(88)
print("Student Marks:", marks)


# -----------------------------------------
# TUPLES — Fixed and Immutable
# -----------------------------------------

print("\n----- TUPLE EXAMPLES -----")

# Example 1: Bank Account Details (Should Not Change)
account_details = ("Rahul", "SBIN0001234", "Savings")
print("Account Details:", account_details)

# Example 2: GPS Coordinates
location = (17.3850, 78.4867)
print("Location Coordinates:", location)


# -----------------------------------------
# SETS — Unique and Fast Lookup
# -----------------------------------------

print("\n----- SET EXAMPLES -----")

# Example 1: Unique Website Visitors
visitors = {101, 102, 103, 101}
print("Unique Visitors:", visitors)

# Example 2: Removing Duplicate Emails
emails = ["a@gmail.com", "b@gmail.com", "a@gmail.com"]
unique_emails = set(emails)
print("Unique Emails:", unique_emails)


# -----------------------------------------
# DICTIONARIES — Structured Key-Value Data
# -----------------------------------------

print("\n----- DICTIONARY EXAMPLES -----")

# Example 1: Student Record
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

print("Student Name:", student["name"])

# Example 2: Phone Book
phone_book = {
    "Aman": 9876543210,
    "Priya": 9123456780
}

print("Priya's Phone Number:", phone_book["Priya"])


# -----------------------------------------
# DECISION GUIDE FUNCTION
# -----------------------------------------

print("\n----- DECISION GUIDE -----")

def choose_data_structure(need_mutable=False, need_unique=False, has_keys=False):
    """
    Decide which Python data structure to use.

    Parameters:
    need_mutable (bool): Does the data need modification?
    need_unique (bool): Should duplicate values be removed?
    has_keys (bool): Does the data have key-value relationships?

    Returns:
    str: Recommended data structure
    """

    if has_keys:
        return "Dictionary"
    if need_unique:
        return "Set"
    if need_mutable:
        return "List"
    return "Tuple"


# Testing the decision function
print("Case 1 (Mutable Data):", choose_data_structure(need_mutable=True))
print("Case 2 (Fixed Data):", choose_data_structure())
print("Case 3 (Unique Values):", choose_data_structure(need_unique=True))
print("Case 4 (Structured Data):", choose_data_structure(has_keys=True))


print("\nProgram Finished Successfully ✅")
