"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorTagsEvent
    target = PlaceMonitorTarget()