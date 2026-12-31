"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorDeserialized
    target = PlaceMonitorTarget()