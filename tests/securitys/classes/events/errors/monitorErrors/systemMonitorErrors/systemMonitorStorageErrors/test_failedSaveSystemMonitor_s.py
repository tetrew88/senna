"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedSaveSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveSystemMonitor
    target = SystemMonitorTarget()
