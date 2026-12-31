"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.failedCheckPlaceMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceMonitorDiff
    target = PlaceMonitorTarget()