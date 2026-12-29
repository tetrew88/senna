"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.roundGauge import *
from tests.commons.commonElementTests_s import *

class Test_roundGauge_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the RoundGauge

            heritage:
                CommonElementTests_s
    """

    coreClass = RoundGauge
