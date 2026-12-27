"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.failedCheckMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMonitorEquality
    target = MonitorTarget()
