"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.failedInspectSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSystemMonitor
    target = SystemMonitorTarget()
