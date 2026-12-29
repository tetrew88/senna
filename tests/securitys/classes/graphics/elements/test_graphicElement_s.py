"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.graphicElement import *
from tests.commons.commonElementTests_s import *

class Test_graphicElement_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the GraphicElement

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                error in a method
    """

    coreClass = GraphicElement
    values = {"elementColumns": 2, "elementRows": 3, "elementIsVisible": True, "elementIsEnabled": True}

    def test_error_in_a_method(self):
        def fail(element):
            raise RuntimeError("test")

        self.instance.set_gesture_method(TOUCH_TAP, fail)
        assert self.instance.receive_gesture(TOUCH_TAP, (1, 1)) == True
        assert [str(error) for error in self.receivedErrors] == ["test"]
        self.receivedErrors.clear()
