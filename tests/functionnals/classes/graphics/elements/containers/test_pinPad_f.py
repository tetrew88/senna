"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.pinPad import *
from tests.commons.commonElementTests_f import *

class Test_pinPad_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the PinPad

            heritage:
                CommonElementTests_f

            test scenarios (in addition to the inherited tests):
                the user writes its code with the finger
    """

    coreClass = PinPad
    values = {"pinText": "Code"}

    def test_functional_finger(self):
        received = []
        pinPad = self.coreClass(elementName="pin", readOnly=False)
        pinPad.set_pin_method(received.append)
        pinPad.create_widget()
        pinPad.move_widget((0, 0, 300, 400))
        pinPad.place_elements()

        for key in ["pin:2", "pin:5", "pin:8", "pin:0", "pin:return"]:
            pinPad.get_element(key).receive_gesture(TOUCH_PRESS, (5, 5))
            pinPad.get_element(key).receive_gesture(TOUCH_RELEASE, (5, 5))

        assert received == ["2580"]
