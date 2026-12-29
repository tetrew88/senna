"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStopEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopEventMonitor
    target = EventMonitorTarget()
