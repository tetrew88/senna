"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.failedCheckMeasureMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureMonitorDiff
    target = MeasureMonitorTarget()