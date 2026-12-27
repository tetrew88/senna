"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorActiveError
    target = SystemMonitorTarget()
