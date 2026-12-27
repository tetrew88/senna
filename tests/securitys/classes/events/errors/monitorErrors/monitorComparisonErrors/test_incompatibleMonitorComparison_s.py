"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.incompatibleMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleMonitorComparison
    target = MonitorTarget()
