"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.failedCheckEventMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventMonitorEquality
    target = EventMonitorTarget()
