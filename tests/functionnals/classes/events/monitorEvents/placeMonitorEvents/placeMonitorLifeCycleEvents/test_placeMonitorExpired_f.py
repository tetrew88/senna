"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorExpired
    target = PlaceMonitorTarget()