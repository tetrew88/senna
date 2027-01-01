"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.failedCheckMeasureMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureMonitorEquality
    target = MeasureMonitorTarget()