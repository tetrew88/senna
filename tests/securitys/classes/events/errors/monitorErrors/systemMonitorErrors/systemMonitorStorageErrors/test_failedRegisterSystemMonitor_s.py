"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedRegisterSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSystemMonitor
    target = SystemMonitorTarget()
