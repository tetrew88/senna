"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorEvent
    target = PlaceMonitorTarget()