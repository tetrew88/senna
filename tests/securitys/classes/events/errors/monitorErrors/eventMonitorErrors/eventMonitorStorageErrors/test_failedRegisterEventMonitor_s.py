"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedRegisterEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterEventMonitor
    target = EventMonitorTarget()
