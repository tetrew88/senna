"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.incompatibleUserMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleUserMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleUserMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleUserMonitorComparison
    target = UserMonitorTarget()
