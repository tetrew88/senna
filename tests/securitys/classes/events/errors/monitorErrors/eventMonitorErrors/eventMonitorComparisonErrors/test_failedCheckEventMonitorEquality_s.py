"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.failedCheckEventMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventMonitorEquality
    target = EventMonitorTarget()
