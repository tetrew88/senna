"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorSaved
    target = PlaceMonitorTarget()