"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedActivateEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateEventMonitor
    target = EventMonitorTarget()
