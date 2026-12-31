"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorConformityChecked
    target = PlaceMonitorTarget()