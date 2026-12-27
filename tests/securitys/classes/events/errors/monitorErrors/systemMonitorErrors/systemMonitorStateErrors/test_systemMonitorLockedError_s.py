"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorLockedError
    target = SystemMonitorTarget()
