"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorTagRemoved
    target = PlaceMonitorTarget()