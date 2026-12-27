"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.failedCheckProcessMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessMonitorDiff
    target = ProcessMonitorTarget()
