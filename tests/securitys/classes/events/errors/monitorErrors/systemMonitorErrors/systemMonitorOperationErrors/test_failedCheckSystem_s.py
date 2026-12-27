"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedCheckSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystem
    target = SystemMonitorTarget()
