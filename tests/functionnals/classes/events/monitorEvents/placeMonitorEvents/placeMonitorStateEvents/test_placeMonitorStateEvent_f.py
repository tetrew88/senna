"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorStateEvent
    target = PlaceMonitorTarget()