"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorCloned
    target = PlaceMonitorTarget()