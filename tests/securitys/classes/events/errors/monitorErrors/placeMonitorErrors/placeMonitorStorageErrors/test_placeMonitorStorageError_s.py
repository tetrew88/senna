"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.placeMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorStorageError
    target = PlaceMonitorTarget()