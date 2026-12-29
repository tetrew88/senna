"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedUnlockModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockModMonitor
    target = ModMonitorTarget()
