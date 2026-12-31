"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorLockedError
    target = PlaceMonitorTarget()