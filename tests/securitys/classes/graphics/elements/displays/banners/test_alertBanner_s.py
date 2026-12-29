"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.banners.alertBanner import *
from tests.commons.commonElementTests_s import *

class Test_alertBanner_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the AlertBanner

            heritage:
                CommonElementTests_s
    """

    coreClass = AlertBanner
    values = {"alertLevel": "error"}
