"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.failedCheckUserMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserMonitorDiff
    target = UserMonitorTarget()
