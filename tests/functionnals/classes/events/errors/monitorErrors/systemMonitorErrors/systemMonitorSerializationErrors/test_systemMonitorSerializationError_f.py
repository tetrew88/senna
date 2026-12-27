"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.systemMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorSerializationError
    target = SystemMonitorTarget()
