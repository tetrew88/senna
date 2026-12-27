"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedLoadSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSystemMonitor
    target = SystemMonitorTarget()
