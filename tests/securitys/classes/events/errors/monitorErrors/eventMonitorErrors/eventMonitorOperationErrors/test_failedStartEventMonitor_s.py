"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStartEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartEventMonitor
    target = EventMonitorTarget()
