"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.userMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorComparisonError
    target = UserMonitorTarget()
