"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorUnlockedError
    target = SystemMonitorTarget()
