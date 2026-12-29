"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.incompatibleUserMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleUserMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleUserMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleUserMonitorComparison
    target = UserMonitorTarget()
