"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedLockModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockModMonitor
    target = ModMonitorTarget()
