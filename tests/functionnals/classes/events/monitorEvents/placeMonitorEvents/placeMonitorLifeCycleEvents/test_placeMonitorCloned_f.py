"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorCloned
    target = PlaceMonitorTarget()