"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.failedCheckApplicationMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplicationMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplicationMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplicationMonitorDiff
    target = ApplicationMonitorTarget()
