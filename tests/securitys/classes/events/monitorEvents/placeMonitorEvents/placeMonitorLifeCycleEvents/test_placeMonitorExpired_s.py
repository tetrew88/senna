"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorExpired
    target = PlaceMonitorTarget()