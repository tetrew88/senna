"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorUnregistered
    target = PlaceMonitorTarget()