"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.placeMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorComparisonError
    target = PlaceMonitorTarget()