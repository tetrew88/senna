"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorEqualityChecked
    target = EventMonitorTarget()
