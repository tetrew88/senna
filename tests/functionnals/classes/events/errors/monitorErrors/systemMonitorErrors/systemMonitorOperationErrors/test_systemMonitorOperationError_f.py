"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.systemMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorOperationError
    target = SystemMonitorTarget()
