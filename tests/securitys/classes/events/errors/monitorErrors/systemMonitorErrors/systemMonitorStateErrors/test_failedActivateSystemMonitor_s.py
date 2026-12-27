"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedActivateSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateSystemMonitor
    target = SystemMonitorTarget()
