"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorComparisonEvent
    target = PlaceMonitorTarget()