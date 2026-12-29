"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorEvent
    target = EventMonitorTarget()
