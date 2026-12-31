"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorInitialized
    target = PlaceMonitorTarget()