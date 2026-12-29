"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.incompatibleModMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleModMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleModMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleModMonitorComparison
    target = ModMonitorTarget()
