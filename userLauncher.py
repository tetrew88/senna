"""
    manage the accounts of senna in a terminal: python userLauncher.py
        - the first time, it creates the first administrator
        - "create" creates an account, "password NAME" gives a new password
        - all the work is done by the class UserConsole
"""

"""extra import"""
import sys

"""core imports"""
from classes.users.userConsole import UserConsole

if __name__ == "__main__":
    sys.exit(UserConsole().run(sys.argv[1:]))
