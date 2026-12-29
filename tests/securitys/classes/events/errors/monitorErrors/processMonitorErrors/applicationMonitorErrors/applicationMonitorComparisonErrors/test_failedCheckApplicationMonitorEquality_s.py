"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.failedCheckApplicationMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplicationMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplicationMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplicationMonitorEquality
    target = ApplicationMonitorTarget()
