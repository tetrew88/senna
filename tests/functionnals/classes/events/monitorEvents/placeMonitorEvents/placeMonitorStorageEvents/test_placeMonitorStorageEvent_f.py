"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorStorageEvent
    target = PlaceMonitorTarget()