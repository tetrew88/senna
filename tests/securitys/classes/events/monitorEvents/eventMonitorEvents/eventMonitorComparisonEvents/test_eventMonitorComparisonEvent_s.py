"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorComparisonEvent
    target = EventMonitorTarget()
