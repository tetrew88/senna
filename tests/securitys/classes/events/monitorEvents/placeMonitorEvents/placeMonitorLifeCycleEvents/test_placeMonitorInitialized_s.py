"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorInitialized
    target = PlaceMonitorTarget()