"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorError
    target = SystemMonitorTarget()
