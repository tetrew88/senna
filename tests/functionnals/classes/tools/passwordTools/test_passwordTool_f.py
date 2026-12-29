"""extra import"""
import unittest

"""core imports"""
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonToolTests_f import *

class Test_passwordTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the PasswordTool

            heritage:
                CommonToolTests_f

            test list:
                two users with the same password
    """

    coreClass = PasswordTool
    baseData = {"id": 1, "readOnly": False}

    def test_scenario_two_users_with_the_same_password(self):
        first = PasswordTool.create_password_hash("motdepasse")
        second = PasswordTool.create_password_hash("motdepasse")
        assert first != second
        assert PasswordTool.check_password("motdepasse", first) == PasswordTool.check_password("motdepasse", second) == True
