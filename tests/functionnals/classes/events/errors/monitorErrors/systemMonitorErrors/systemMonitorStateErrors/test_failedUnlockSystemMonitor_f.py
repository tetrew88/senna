"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedUnlockSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSystemMonitor
    target = SystemMonitorTarget()
