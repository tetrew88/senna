"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.banners.alertBanner import *
from tests.commons.commonElementTests_f import *

class Test_alertBanner_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the AlertBanner

            heritage:
                CommonElementTests_f
    """

    coreClass = AlertBanner
    values = {"alertLevel": "error"}
