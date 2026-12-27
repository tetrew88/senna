"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorActiveError
    target = SystemMonitorTarget()
