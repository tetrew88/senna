"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorTagAdded
    target = PlaceMonitorTarget()