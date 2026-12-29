"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.failedCheckUserMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserMonitorEquality
    target = UserMonitorTarget()
