"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.placeMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorStorageError
    target = PlaceMonitorTarget()