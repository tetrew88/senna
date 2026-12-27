"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.incompatibleSystemMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSystemMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSystemMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSystemMonitorComparison
    target = SystemMonitorTarget()
