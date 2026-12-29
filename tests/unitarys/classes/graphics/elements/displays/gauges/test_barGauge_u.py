"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.barGauge import *
from tests.commons.commonElementTests_u import *

class Test_barGauge_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the BarGauge

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                place parts
    """

    coreClass = BarGauge

    def test_place_parts(self):
        self.instance.update({"gaugeMinimum": 0, "gaugeMaximum": 100, "gaugeValue": 50})
        self.instance.place_parts(200, 100)
        assert self.instance.get_part("track").elementArea[2] == 200
        assert self.instance.get_part("line").elementArea[2] == 100
