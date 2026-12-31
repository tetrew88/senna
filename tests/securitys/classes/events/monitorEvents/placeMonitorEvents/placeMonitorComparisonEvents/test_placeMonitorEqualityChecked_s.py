"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorEqualityChecked
    target = PlaceMonitorTarget()