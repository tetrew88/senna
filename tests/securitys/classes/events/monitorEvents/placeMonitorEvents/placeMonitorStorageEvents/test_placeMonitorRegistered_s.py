"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorRegistered
    target = PlaceMonitorTarget()