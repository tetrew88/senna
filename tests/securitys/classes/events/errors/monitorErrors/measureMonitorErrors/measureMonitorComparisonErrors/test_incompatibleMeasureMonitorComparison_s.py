"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.incompatibleMeasureMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleMeasureMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleMeasureMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleMeasureMonitorComparison
    target = MeasureMonitorTarget()