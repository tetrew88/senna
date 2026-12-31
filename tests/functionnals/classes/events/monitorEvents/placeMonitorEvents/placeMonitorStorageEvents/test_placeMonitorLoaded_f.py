"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorLoaded
    target = PlaceMonitorTarget()