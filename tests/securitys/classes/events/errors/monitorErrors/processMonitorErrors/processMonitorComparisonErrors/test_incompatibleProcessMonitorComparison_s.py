"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.incompatibleProcessMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProcessMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProcessMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProcessMonitorComparison
    target = ProcessMonitorTarget()
