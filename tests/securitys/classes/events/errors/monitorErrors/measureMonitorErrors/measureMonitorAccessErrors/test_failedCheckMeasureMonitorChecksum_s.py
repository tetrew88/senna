"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.failedCheckMeasureMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureMonitorChecksum
    target = MeasureMonitorTarget()