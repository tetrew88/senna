"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.statusLight import *
from tests.commons.commonElementTests_f import *

class Test_statusLight_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the StatusLight

            heritage:
                CommonElementTests_f
    """

    coreClass = StatusLight
    values = {"lightColor": "error"}
