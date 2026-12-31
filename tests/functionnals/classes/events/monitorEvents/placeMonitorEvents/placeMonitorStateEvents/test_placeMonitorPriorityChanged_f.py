"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorPriorityChanged
    target = PlaceMonitorTarget()