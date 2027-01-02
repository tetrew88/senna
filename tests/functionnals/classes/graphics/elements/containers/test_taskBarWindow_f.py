"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.taskBarWindow import *
from tests.commons.commonElementTests_f import *

class Test_taskBarWindow_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the TaskBarWindow

            heritage:
                CommonElementTests_f
    """

    coreClass = TaskBarWindow
    values = {"taskBarSide": "bottom", "windowPages": [{"name": "first", "icon": "A", "elements": []}, {"name": "second", "icon": "", "elements": []}], "windowPage": "first", "sideBarIsVisible": True}

    def test_scenario_window(self):
        # a window is only shown by open
        widget = self.instance.create_widget()
        assert widget.isVisible() == False
        assert self.instance.open() == True
