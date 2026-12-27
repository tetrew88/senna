"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorPriorityError
    target = SystemMonitorTarget()
