"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorInactiveError
    target = PlaceMonitorTarget()