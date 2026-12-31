"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorLocked
    target = PlaceMonitorTarget()