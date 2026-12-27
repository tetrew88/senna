"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedUnregisterSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSystemMonitor
    target = SystemMonitorTarget()
