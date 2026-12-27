"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorLifeCycleEvent
    target = SystemMonitorTarget()
