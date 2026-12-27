"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorInactiveError
    target = SystemMonitorTarget()
