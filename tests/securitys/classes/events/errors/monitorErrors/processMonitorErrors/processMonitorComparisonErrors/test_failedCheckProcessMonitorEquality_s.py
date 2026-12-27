"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.failedCheckProcessMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessMonitorEquality
    target = ProcessMonitorTarget()
