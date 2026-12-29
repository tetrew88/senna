"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.barGauge import *
from tests.commons.commonElementTests_f import *

class Test_barGauge_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the BarGauge

            heritage:
                CommonElementTests_f
    """

    coreClass = BarGauge
