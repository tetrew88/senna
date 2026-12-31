"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorComparisonEvent
    target = PlaceMonitorTarget()