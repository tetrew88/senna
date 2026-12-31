"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorAccessEvent
    target = PlaceMonitorTarget()