"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorError
    target = PlaceMonitorTarget()