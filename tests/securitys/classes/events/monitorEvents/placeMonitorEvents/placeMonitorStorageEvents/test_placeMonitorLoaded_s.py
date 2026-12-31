"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorLoaded
    target = PlaceMonitorTarget()