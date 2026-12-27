"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStopMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopMonitor
    target = MonitorTarget()
