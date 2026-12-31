"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorInspected
    target = PlaceMonitorTarget()