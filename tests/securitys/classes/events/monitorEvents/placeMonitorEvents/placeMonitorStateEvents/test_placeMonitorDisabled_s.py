"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorDisabled
    target = PlaceMonitorTarget()