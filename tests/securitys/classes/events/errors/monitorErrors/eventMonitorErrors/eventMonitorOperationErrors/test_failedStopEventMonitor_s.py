"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStopEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopEventMonitor
    target = EventMonitorTarget()
