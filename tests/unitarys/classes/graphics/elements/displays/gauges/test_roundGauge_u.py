"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.gauges.roundGauge import *
from tests.commons.commonElementTests_u import *

class Test_roundGauge_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the RoundGauge

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                letter size
    """

    coreClass = RoundGauge

    def test_letter_size(self):
        self.instance.place_parts(400, 100)
        assert self.instance.get_part("value").partSize == "text"
        self.instance.place_parts(400, 400)
        assert self.instance.get_part("value").partSize == "bigText"
        assert self.instance.get_part("line").elementArea == [0, 0, 400, 400]
