"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorStarted
    target = PlaceMonitorTarget()