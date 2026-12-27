"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedCloneSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSystemMonitor
    target = SystemMonitorTarget()
