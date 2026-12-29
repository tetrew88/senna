"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedDisableModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableModMonitor
    target = ModMonitorTarget()
