"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorStorageEvent
    target = PlaceMonitorTarget()