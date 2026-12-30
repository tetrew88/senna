"""extra import"""
import unittest

"""core imports"""
from classes.users.userConsole import *
from tests.commons.testHelpers.testUsers import *

class Test_userConsole_s(UsersTests, unittest.TestCase):
    """
        security testing class of the UserConsole

            heritage:
                UsersTests

            test list:
                password written in the command
    """

    def test_security_password_written_in_the_command(self):
        # the commands stay in the history of the terminal: a password written there is refused
        console = UserConsole()
        written = []
        console.write = lambda name, *values: written.append(name)
        manager = self.create_manager()
        assert console.run(["password", "tetrew", "new password"], manager._userStorage.storagePath) == 1
        assert written == ["help"]
        assert manager.login("tetrew", PASSWORD) != False
