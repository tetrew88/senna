"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.failedCheckProcessMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessMonitorEquality
    target = ProcessMonitorTarget()
