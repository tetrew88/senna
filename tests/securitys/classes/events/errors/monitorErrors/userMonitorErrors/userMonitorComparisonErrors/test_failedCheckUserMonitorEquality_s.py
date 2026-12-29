"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.failedCheckUserMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserMonitorEquality
    target = UserMonitorTarget()
