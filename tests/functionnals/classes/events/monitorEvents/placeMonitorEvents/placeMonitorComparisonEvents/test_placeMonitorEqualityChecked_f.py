"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorEqualityChecked
    target = PlaceMonitorTarget()