"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.users import userConsole as consoleModule
from classes.users.userConsole import *
from tests.commons.testHelpers.testUsers import *

class Test_userConsole_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the UserConsole

            heritage:
                UsersTests

            test list:
                commands
    """

    def execute(self, arguments, names=(), passwords=()):
        """
            method used for execute a command with the answers of the user (return: (exit code, shown text))
        """
        with mock.patch("builtins.input", side_effect=names), mock.patch.object(consoleModule.getpass, "getpass", side_effect=passwords), mock.patch("builtins.print") as show:
            code = UserConsole().run(arguments, os.path.join(self.directory, "users", "users.sen"))

        return code, "\n".join(call.args[0] for call in show.call_args_list)

    def test_scenario_user_of_the_computer(self):
        with mock.patch.object(UserTool, "get_system_user_name", return_value="senna"), mock.patch.object(UserTool, "check_system_password", return_value=False) as check:
            # refused by the computer, then too short for senna
            assert self.execute([], [""], [PASSWORD, PASSWORD, PASSWORD])[0] == 1
            check.return_value = True
            assert self.execute([], [""], ["short", PASSWORD, PASSWORD])[0] == 1
            code, text = self.execute([], [], [PASSWORD])
        assert (code, "- senna (Admin)" in text) == (0, True)

    def test_scenario_commands(self):
        assert self.execute([], [""], ["", PASSWORD, PASSWORD])[0] == 1
        code, text = self.execute([], ["tetrew"], ["", PASSWORD, PASSWORD])
        assert (code, "- tetrew (Admin)" in text) == (0, True)
        assert self.execute(["create"], ["lea", "SuperUser"], [PASSWORD] * 2)[0] == 0
        assert self.execute(["create"], ["tom", "bad"], [PASSWORD] * 2)[0] == 1
        assert self.execute(["create"], ["tom", "Invited"], ["short"])[0] == 1
        assert self.execute([]) == (0, "- lea (SuperUser)\n- tetrew (Admin)")
        assert self.execute(["password", "tetrew"], [], [OTHER_PASSWORD] * 2)[0] == 0
        assert self.execute(["password", "unknown"], [], [OTHER_PASSWORD] * 2)[0] == 1
        assert self.execute(["other"]) == (1, USER_CONSOLE_TEXTS["help"])

        manager = UserManager(readOnly=False)
        assert manager.open(self.create_storage()) == True
        assert manager.login("tetrew", OTHER_PASSWORD) != False
