"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedLockMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockMonitor
    target = MonitorTarget()
