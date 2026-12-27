"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStartSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartSystemMonitor
    target = SystemMonitorTarget()
