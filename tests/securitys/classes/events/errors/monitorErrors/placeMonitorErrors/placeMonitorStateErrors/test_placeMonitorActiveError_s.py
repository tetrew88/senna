"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorActiveError
    target = PlaceMonitorTarget()