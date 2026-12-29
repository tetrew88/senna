"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.statusLight import *
from tests.commons.commonElementTests_s import *

class Test_statusLight_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the StatusLight

            heritage:
                CommonElementTests_s
    """

    coreClass = StatusLight
    values = {"lightColor": "error"}
