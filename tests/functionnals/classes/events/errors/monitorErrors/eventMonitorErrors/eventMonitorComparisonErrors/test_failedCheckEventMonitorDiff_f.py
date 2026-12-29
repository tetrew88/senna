"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.failedCheckEventMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventMonitorDiff
    target = EventMonitorTarget()
