"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.pagedWindow import *
from tests.commons.commonElementTests_s import *

class Test_pagedWindow_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the PagedWindow

            heritage:
                CommonElementTests_s
    """

    coreClass = PagedWindow
    values = {"windowPages": [{"name": "first", "icon": "A", "elements": []}, {"name": "second", "icon": "", "elements": []}], "windowPage": "first", "sideBarIsVisible": True}
