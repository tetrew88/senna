"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.gauge import *
from tests.commons.commonElementTests_f import *

class Test_gauge_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the Gauge

            heritage:
                CommonElementTests_f
    """

    coreClass = Gauge
    values = {"gaugeValue": 20, "gaugeMinimum": 10, "gaugeMaximum": 50, "gaugeUnit": "W", "gaugeColor": "good", "gaugeHasLevels": True}
