"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorTagsEvent
    target = PlaceMonitorTarget()