"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorAccessEvent
    target = PlaceMonitorTarget()