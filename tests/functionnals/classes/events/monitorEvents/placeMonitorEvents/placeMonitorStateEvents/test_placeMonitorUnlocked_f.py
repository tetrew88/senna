"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorUnlocked
    target = PlaceMonitorTarget()