"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorError
    target = SystemMonitorTarget()
