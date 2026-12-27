"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.failedCheckMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMonitorDiff
    target = MonitorTarget()
