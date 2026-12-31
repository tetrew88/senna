"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorActiveError
    target = PlaceMonitorTarget()