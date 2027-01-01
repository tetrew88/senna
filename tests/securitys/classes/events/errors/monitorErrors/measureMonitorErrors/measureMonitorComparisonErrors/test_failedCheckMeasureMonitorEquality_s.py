"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.failedCheckMeasureMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureMonitorEquality
    target = MeasureMonitorTarget()