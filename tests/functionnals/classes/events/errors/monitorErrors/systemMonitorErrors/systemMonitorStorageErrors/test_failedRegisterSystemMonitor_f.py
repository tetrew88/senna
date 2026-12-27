"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedRegisterSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSystemMonitor
    target = SystemMonitorTarget()
