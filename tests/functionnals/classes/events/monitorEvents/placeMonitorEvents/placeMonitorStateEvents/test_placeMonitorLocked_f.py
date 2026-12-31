"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorLocked
    target = PlaceMonitorTarget()