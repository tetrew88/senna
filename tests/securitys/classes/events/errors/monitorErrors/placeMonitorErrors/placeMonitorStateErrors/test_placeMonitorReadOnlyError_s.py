"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorReadOnlyError
    target = PlaceMonitorTarget()