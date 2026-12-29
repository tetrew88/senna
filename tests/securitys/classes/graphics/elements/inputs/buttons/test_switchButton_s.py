"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.switchButton import *
from tests.commons.commonElementTests_s import *

class Test_switchButton_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the SwitchButton

            heritage:
                CommonElementTests_s
    """

    coreClass = SwitchButton
    values = {"switchIsOn": True}
