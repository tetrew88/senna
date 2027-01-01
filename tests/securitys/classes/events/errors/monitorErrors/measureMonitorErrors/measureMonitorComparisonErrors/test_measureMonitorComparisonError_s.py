"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.measureMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorComparisonError
    target = MeasureMonitorTarget()