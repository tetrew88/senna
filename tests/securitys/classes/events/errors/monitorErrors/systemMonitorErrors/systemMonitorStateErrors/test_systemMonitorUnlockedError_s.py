"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorUnlockedError
    target = SystemMonitorTarget()
