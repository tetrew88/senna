"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorStateError
    target = PlaceMonitorTarget()