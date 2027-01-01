"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.failedCheckMeasureMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureMonitorDiff
    target = MeasureMonitorTarget()