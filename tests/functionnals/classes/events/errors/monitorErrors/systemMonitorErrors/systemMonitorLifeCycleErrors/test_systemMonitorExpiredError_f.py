"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.systemMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorExpiredError
    target = SystemMonitorTarget()
