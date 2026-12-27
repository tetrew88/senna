"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorStateError
    target = SystemMonitorTarget()
