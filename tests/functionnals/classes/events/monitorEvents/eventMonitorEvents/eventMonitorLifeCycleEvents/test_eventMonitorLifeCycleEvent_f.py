"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorLifeCycleEvent
    target = EventMonitorTarget()
