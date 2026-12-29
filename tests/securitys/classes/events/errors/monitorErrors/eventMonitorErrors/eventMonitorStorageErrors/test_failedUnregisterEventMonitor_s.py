"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedUnregisterEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterEventMonitor
    target = EventMonitorTarget()
