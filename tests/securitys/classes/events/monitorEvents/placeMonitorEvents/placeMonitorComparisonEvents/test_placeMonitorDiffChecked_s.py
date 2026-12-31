"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorDiffChecked
    target = PlaceMonitorTarget()