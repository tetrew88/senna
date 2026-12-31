"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorInactiveError
    target = PlaceMonitorTarget()