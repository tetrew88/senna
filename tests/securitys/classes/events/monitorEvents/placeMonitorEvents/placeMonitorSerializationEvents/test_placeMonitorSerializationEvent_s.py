"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorSerializationEvent
    target = PlaceMonitorTarget()