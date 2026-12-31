"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorStateEvent
    target = PlaceMonitorTarget()