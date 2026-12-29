"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.sideBarHandle import *
from tests.commons.commonElementTests_u import *

class Test_sideBarHandle_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the SideBarHandle

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                gestures
                place parts
    """

    coreClass = SideBarHandle

    def test_gestures(self):
        received = []
        self.instance.set_change_method(received.append)
        self.instance.receive_gesture(TOUCH_TAP, (1, 1))
        self.instance.receive_gesture(TOUCH_SWIPES["right"], (1, 1))
        self.instance.receive_gesture(TOUCH_SWIPES["left"], (1, 1))
        assert received == [True, True]

    def test_place_parts(self):
        self.instance.place_parts(24, 600)
        assert self.instance.get_part("background").elementArea == [2, 264, 20, 72]
        self.instance.place_parts(24, 30)
        assert self.instance.get_part("background").elementArea == [2, 0, 20, 30]
