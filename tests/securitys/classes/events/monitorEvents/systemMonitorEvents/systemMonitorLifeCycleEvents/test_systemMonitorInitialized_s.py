"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorInitialized
    target = SystemMonitorTarget()
