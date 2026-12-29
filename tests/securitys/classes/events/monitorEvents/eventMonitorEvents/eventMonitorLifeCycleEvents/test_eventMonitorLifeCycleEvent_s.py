"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorLifeCycleEvent
    target = EventMonitorTarget()
