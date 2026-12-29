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

            test list (in addition to the inherited tests):
                receive change
    """

    coreClass = SwitchButton
    values = {"switchIsOn": True}
    badValues = {"switchIsOn": [1, "True"]}

    def test_receive_change(self):
        received = []
        self.instance.set_change_method(received.append)
        self.instance.switchIsOn = False
        assert self.instance.receive_change(True) == True
        assert (self.instance.get_change_value(), received) == (True, [True])
        assert self.instance.receive_change("True") == False
        assert self.coreClass().receive_change(True) == False
