"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.systemMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorOperationError
    target = SystemMonitorTarget()
