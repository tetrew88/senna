"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.failedCheckMeasureMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureMonitorChecksum
    target = MeasureMonitorTarget()