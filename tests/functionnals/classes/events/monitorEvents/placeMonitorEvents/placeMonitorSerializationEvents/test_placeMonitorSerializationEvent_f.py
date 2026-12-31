"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorSerializationEvent
    target = PlaceMonitorTarget()