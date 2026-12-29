"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedUnlockEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockEventMonitor
    target = EventMonitorTarget()
