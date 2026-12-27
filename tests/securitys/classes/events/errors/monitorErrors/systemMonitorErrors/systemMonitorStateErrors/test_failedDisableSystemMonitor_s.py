"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedDisableSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableSystemMonitor
    target = SystemMonitorTarget()
