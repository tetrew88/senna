"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.incompatibleMeasureMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleMeasureMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleMeasureMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleMeasureMonitorComparison
    target = MeasureMonitorTarget()