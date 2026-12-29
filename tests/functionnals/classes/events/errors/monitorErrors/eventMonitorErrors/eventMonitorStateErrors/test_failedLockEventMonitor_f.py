"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedLockEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockEventMonitor
    target = EventMonitorTarget()
