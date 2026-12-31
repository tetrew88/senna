"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorPriorityChanged
    target = PlaceMonitorTarget()