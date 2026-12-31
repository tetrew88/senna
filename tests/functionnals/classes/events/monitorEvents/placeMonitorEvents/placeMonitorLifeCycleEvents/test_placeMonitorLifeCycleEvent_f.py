"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorLifeCycleEvent
    target = PlaceMonitorTarget()