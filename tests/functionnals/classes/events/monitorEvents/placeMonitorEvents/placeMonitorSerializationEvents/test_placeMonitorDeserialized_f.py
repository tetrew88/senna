"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorDeserialized
    target = PlaceMonitorTarget()