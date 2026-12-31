"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.placeMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorOperationError
    target = PlaceMonitorTarget()