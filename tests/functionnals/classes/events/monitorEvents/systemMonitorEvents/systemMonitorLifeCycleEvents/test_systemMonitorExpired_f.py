"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorExpired
    target = SystemMonitorTarget()
