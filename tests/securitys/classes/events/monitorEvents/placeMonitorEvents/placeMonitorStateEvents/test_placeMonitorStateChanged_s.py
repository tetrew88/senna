"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorStateChanged
    target = PlaceMonitorTarget()