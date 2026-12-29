"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedUnlockEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockEventMonitor
    target = EventMonitorTarget()
