"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedSaveSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSystemMonitor
    target = SystemMonitorTarget()
