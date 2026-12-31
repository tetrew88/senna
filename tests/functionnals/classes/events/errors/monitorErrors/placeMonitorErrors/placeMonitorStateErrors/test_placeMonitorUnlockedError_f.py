"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorUnlockedError
    target = PlaceMonitorTarget()