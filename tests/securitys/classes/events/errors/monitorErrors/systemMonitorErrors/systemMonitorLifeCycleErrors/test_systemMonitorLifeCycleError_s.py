"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.systemMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorLifeCycleError
    target = SystemMonitorTarget()
