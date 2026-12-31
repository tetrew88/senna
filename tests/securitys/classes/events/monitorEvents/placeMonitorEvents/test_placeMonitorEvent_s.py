"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorEvent
    target = PlaceMonitorTarget()