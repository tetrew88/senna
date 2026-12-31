"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorPriorityError
    target = PlaceMonitorTarget()