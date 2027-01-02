"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.pinPad import *
from tests.commons.commonElementTests_s import *

class Test_pinPad_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the PinPad

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                the code is never saved
    """

    coreClass = PinPad
    values = {"pinText": "Code"}

    def test_security_pin_never_saved(self):
        pinPad = self.coreClass(elementName="pin", readOnly=False)

        for key in "739164":
            pinPad.press_key(key)

        assert "739164" not in str(pinPad) + pinPad.to_json() + str(pinPad.get_element("pinCode").to_dict())

    # the keys are created with the widget, also for a locked pad
    test_locked_element = None
