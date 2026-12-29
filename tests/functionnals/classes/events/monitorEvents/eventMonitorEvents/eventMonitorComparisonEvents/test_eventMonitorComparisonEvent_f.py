"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorComparisonEvent
    target = EventMonitorTarget()
