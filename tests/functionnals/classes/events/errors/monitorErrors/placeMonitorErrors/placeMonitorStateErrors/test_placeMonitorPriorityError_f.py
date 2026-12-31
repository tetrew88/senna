"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorPriorityError
    target = PlaceMonitorTarget()