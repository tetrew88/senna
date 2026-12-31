"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.placeMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorAccessError
    target = PlaceMonitorTarget()