"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorOperationEvent
    target = PlaceMonitorTarget()