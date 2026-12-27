"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorStateError
    target = SystemMonitorTarget()
