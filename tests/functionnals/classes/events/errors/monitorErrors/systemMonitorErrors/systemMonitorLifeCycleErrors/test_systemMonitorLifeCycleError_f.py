"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.systemMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorLifeCycleError
    target = SystemMonitorTarget()
