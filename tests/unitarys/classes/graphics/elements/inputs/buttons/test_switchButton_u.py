"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.switchButton import *
from tests.commons.commonElementTests_u import *

class Test_switchButton_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the SwitchButton

            heritage:
                CommonElementTests_u
    """

    coreClass = SwitchButton
    values = {"switchIsOn": True}
    badValues = {"switchIsOn": [1, "True"]}
