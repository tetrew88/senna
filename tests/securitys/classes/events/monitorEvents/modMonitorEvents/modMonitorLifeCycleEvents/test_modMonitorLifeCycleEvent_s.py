"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorLifeCycleEvent
    target = ModMonitorTarget()
