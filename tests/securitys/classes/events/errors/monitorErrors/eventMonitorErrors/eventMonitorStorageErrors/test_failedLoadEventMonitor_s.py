"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedLoadEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadEventMonitor
    target = EventMonitorTarget()
