"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.placeMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorComparisonError
    target = PlaceMonitorTarget()