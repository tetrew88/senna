"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedDisableEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableEventMonitor
    target = EventMonitorTarget()
