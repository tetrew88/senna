"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorSerialized
    target = PlaceMonitorTarget()