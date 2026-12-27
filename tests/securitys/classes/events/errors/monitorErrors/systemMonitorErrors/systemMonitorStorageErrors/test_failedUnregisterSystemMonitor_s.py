"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedUnregisterSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSystemMonitor
    target = SystemMonitorTarget()
