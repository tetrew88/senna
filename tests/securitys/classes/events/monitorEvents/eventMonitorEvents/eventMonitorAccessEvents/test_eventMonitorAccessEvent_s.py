"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorAccessEvent
    target = EventMonitorTarget()
