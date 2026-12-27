"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.systemMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorExpiredError
    target = SystemMonitorTarget()
