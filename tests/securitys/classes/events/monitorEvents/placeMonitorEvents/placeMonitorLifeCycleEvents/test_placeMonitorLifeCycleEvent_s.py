"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorLifeCycleEvent
    target = PlaceMonitorTarget()