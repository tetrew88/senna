"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.systemMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorStorageError
    target = SystemMonitorTarget()
