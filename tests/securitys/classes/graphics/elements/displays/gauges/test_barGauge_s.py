"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.barGauge import *
from tests.commons.commonElementTests_s import *

class Test_barGauge_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the BarGauge

            heritage:
                CommonElementTests_s
    """

    coreClass = BarGauge
