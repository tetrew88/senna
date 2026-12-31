"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorTagAdded
    target = PlaceMonitorTarget()