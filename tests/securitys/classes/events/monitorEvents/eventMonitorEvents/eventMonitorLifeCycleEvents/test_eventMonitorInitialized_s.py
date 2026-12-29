"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorInitialized
    target = EventMonitorTarget()
