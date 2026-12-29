"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.passwordInput import *
from tests.commons.commonElementTests_u import *

class Test_passwordInput_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the PasswordInput

            heritage:
                CommonElementTests_u
    """

    coreClass = PasswordInput
