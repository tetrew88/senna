"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorInitialized
    target = SystemMonitorTarget()
