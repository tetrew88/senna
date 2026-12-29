"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedUnregisterModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterModMonitor
    target = ModMonitorTarget()
