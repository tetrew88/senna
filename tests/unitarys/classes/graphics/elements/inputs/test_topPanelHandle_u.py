"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.topPanelHandle import *
from tests.commons.commonElementTests_u import *

class Test_topPanelHandle_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the TopPanelHandle

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                gestures
    """

    coreClass = TopPanelHandle

    def test_gestures(self):
        received = []
        self.instance.set_change_method(received.append)
        self.instance.receive_gesture(TOUCH_TAP, (1, 1))
        assert received == [True]
        # movement without press
        self.instance.receive_gesture(TOUCH_DRAG, (1, 90))
        self.instance.receive_gesture(TOUCH_PRESS, (1, 1))
        # not enough, then to the side
        self.instance.receive_gesture(TOUCH_DRAG, (1, 5))
        self.instance.receive_gesture(TOUCH_DRAG, (90, 5))
        assert received == [True]
        # one time by movement
        self.instance.receive_gesture(TOUCH_DRAG, (1, 30))
        self.instance.receive_gesture(TOUCH_DRAG, (1, 60))
        self.instance.receive_gesture(TOUCH_RELEASE, (1, 60))
        assert received == [True, True]
