# Demo code for the analyzer. Do not use these patterns in real applications.

password = "admin123"

user_id = input("Enter user id: ")
query = "SELECT * FROM users WHERE id=" + user_id

import os
os.system("ping " + user_id)
