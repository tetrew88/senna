"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorTagsUpdated
    target = PlaceMonitorTarget()