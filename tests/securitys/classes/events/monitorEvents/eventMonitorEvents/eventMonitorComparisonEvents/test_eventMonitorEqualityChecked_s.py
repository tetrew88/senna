"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorEqualityChecked
    target = EventMonitorTarget()
