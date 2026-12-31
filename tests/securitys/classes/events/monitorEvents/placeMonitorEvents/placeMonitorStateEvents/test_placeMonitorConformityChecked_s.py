"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorConformityChecked
    target = PlaceMonitorTarget()