"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.invalidMeasureMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidMeasureMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidMeasureMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidMeasureMonitorChecksum
    target = MeasureMonitorTarget()