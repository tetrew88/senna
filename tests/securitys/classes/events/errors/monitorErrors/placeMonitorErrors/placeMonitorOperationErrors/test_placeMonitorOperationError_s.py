"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.placeMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorOperationError
    target = PlaceMonitorTarget()