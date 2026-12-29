"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.passwordInput import *
from tests.commons.commonElementTests_s import *

class Test_passwordInput_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the PasswordInput

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                hidden password
    """

    coreClass = PasswordInput

    def test_hidden_password(self):
        password = self.create(inputValue="secret password")
        assert password.get_input() == "secret password"
        assert "secret password" not in str(password.to_dict()) + str(password)
        password.create_widget()
        assert password._field.displayText() != "secret password"
        password.remove_widget()
