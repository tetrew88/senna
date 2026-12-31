"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorUnregistered
    target = PlaceMonitorTarget()