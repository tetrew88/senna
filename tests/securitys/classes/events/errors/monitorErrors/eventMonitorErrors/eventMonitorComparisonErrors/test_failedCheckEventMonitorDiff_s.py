"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.failedCheckEventMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventMonitorDiff
    target = EventMonitorTarget()
