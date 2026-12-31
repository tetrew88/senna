"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorSaved
    target = PlaceMonitorTarget()