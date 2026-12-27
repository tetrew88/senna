"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorLifeCycleEvent
    target = MonitorTarget()
