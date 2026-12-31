"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.incompatiblePlaceMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatiblePlaceMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatiblePlaceMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatiblePlaceMonitorComparison
    target = PlaceMonitorTarget()