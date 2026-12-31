"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.placeMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorSerializationError
    target = PlaceMonitorTarget()