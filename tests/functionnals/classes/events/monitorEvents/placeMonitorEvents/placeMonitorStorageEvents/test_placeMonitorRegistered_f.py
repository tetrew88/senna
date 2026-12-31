"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorRegistered
    target = PlaceMonitorTarget()