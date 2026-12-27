"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorInactiveError
    target = SystemMonitorTarget()
