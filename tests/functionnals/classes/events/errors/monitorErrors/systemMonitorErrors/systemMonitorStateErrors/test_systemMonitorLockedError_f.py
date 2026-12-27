"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorLockedError
    target = SystemMonitorTarget()
