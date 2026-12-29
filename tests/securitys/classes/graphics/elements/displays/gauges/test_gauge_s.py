"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.gauge import *
from tests.commons.commonElementTests_s import *

class Test_gauge_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the Gauge

            heritage:
                CommonElementTests_s
    """

    coreClass = Gauge
    values = {"gaugeValue": 20, "gaugeMinimum": 10, "gaugeMaximum": 50, "gaugeUnit": "W", "gaugeColor": "good", "gaugeHasLevels": True}
