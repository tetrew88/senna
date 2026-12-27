"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedCreateSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSystemMonitor
    target = SystemMonitorTarget()
