"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.gauge import *
from tests.commons.commonElementTests_u import *

class Test_gauge_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the Gauge

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                values
                colors
    """

    coreClass = Gauge
    values = {"gaugeValue": 20, "gaugeMinimum": 10, "gaugeMaximum": 50, "gaugeUnit": "W", "gaugeColor": "good", "gaugeHasLevels": True}
    badValues = {"gaugeValue": ["1", None, True, float("nan")], "gaugeMinimum": ["1", None, True, float("nan")], "gaugeMaximum": ["1", None, True, float("nan")], "gaugeUnit": [1, None], "gaugeColor": ["#12", 1], "gaugeHasLevels": [1, "True"]}

    def test_values(self):
        assert self.instance.get_percentage() == 25
        assert self.instance.get_value_text() == "20 W"
        self.instance.update({"gaugeValue": 20.55, "gaugeUnit": ""})
        assert self.instance.get_value_text() in ("20.5", "20.6")
        self.instance.gaugeValue = 100
        assert self.instance.get_percentage() == 100
        self.instance.gaugeMinimum = 100
        assert self.instance.get_percentage() == 0

    def test_colors(self):
        assert self.instance.get_value_color() == "good"
        self.instance.gaugeValue = 50
        assert self.instance.get_value_color() == GRAPHIC_THEME_COLORS["error"]
        self.instance.gaugeHasLevels = False
        assert self.instance.get_value_color() == "good"
