"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorLifeCycleEvent
    target = SystemMonitorTarget()
