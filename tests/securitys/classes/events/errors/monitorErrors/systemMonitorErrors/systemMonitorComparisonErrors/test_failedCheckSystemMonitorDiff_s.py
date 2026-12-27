"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.failedCheckSystemMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemMonitorDiff
    target = SystemMonitorTarget()
