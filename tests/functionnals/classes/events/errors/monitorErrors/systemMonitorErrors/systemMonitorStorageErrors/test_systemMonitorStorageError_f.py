"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.systemMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorStorageError
    target = SystemMonitorTarget()
