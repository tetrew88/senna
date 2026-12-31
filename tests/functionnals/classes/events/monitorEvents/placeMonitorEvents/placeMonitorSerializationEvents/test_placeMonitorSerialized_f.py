"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorSerialized
    target = PlaceMonitorTarget()