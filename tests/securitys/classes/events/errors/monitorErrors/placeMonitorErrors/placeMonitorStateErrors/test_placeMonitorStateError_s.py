"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorStateError
    target = PlaceMonitorTarget()