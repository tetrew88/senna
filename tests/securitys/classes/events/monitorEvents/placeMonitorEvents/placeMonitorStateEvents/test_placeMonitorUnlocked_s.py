"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorUnlocked
    target = PlaceMonitorTarget()