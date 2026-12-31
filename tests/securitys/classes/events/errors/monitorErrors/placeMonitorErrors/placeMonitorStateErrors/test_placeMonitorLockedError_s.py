"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorLockedError
    target = PlaceMonitorTarget()