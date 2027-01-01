"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.invalidMeasureMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidMeasureMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidMeasureMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidMeasureMonitorChecksum
    target = MeasureMonitorTarget()