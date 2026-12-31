"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorStopped
    target = PlaceMonitorTarget()