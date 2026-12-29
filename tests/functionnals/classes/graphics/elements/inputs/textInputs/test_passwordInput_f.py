"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.passwordInput import *
from tests.commons.commonElementTests_f import *

class Test_passwordInput_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the PasswordInput

            heritage:
                CommonElementTests_f
    """

    coreClass = PasswordInput
