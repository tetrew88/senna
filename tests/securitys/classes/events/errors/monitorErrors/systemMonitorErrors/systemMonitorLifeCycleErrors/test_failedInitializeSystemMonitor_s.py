"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedInitializeSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSystemMonitor
    target = SystemMonitorTarget()
