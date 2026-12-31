"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.placeMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorSerializationError
    target = PlaceMonitorTarget()