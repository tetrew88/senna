"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.roundGauge import *
from tests.commons.commonElementTests_f import *

class Test_roundGauge_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the RoundGauge

            heritage:
                CommonElementTests_f
    """

    coreClass = RoundGauge
