"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedStopModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopModMonitor
    target = ModMonitorTarget()
