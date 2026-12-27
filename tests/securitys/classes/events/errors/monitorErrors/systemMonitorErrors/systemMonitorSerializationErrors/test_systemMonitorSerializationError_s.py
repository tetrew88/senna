"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.systemMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorSerializationError
    target = SystemMonitorTarget()
