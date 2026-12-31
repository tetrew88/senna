"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.incompatiblePlaceMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatiblePlaceMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatiblePlaceMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatiblePlaceMonitorComparison
    target = PlaceMonitorTarget()