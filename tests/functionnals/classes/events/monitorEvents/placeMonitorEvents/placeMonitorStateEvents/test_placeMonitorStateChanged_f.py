"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorStateChanged
    target = PlaceMonitorTarget()