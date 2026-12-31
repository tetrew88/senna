"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorStopped
    target = PlaceMonitorTarget()