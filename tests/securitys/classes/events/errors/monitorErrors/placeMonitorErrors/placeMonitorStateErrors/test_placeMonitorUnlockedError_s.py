"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorUnlockedError
    target = PlaceMonitorTarget()