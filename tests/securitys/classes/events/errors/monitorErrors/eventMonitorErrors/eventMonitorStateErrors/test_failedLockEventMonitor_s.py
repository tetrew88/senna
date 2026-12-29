"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedLockEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockEventMonitor
    target = EventMonitorTarget()
