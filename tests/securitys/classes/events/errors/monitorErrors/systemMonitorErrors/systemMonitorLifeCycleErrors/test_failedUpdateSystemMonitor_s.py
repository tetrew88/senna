"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedUpdateSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemMonitor
    target = SystemMonitorTarget()
