"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.taskBarWindow import *
from tests.commons.commonElementTests_s import *

class Test_taskBarWindow_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the TaskBarWindow

            heritage:
                CommonElementTests_s
    """

    coreClass = TaskBarWindow
    values = {"taskBarSide": "bottom", "windowPages": [{"name": "first", "icon": "A", "elements": []}, {"name": "second", "icon": "", "elements": []}], "windowPage": "first", "sideBarIsVisible": True}
