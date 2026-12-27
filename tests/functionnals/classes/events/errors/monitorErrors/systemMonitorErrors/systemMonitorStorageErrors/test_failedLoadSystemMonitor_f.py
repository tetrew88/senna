"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedLoadSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadSystemMonitor
    target = SystemMonitorTarget()
