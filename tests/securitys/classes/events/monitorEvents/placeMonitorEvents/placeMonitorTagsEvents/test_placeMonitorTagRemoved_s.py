"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorTagRemoved
    target = PlaceMonitorTarget()