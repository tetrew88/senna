"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedSaveEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveEventMonitor
    target = EventMonitorTarget()
