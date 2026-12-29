"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedUnregisterEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterEventMonitor
    target = EventMonitorTarget()
