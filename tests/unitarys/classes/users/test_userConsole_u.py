"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.users import userConsole as consoleModule
from classes.users.userConsole import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_userConsole_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserConsole

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                ask
                ask password
                unavailable
                bad creation
    """

    coreClass = UserConsole

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = UserConsole()

    def test_ask(self):
        with mock.patch("builtins.input", return_value="lea") as ask:
            assert self.instance.ask("category", "Admin") == "lea"
        ask.assert_called_once_with("Cat\u00e9gorie (Admin) : ")

    def test_ask_password(self):
        for answers, password in [([PASSWORD, PASSWORD], PASSWORD), ([PASSWORD, OTHER_PASSWORD], ""), (["short"], "")]:
            with mock.patch.object(consoleModule.getpass, "getpass", side_effect=answers), mock.patch("builtins.print") as show:
                assert self.instance.ask_password() == password
            assert show.called == (password == "")

    def test_unavailable(self):
        with mock.patch.object(EncryptedUserStorage, "open", return_value=False), mock.patch("builtins.print") as show:
            assert self.instance.run([], os.path.join(self.directory, "users.sen")) == 1
        show.assert_called_once_with(USER_CONSOLE_TEXTS["unavailable"])

    def test_bad_creation(self):
        with self.assertRaises(TypeError):
            UserConsole(id="bad")
