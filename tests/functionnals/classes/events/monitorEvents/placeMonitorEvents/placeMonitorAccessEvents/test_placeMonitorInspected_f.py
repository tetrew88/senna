"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorInspected
    target = PlaceMonitorTarget()