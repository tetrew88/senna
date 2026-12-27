"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.systemMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorAccessError
    target = SystemMonitorTarget()
