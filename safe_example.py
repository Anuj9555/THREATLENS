import os

user_id = input("Enter user id: ")

# Example of a parameterized database operation:
query = "SELECT * FROM users WHERE id = ?"
params = (user_id,)

# Store secrets outside source code:
api_key = os.getenv("API_KEY")
