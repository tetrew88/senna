"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorReadOnlyError
    target = SystemMonitorTarget()
