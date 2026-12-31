"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.failedCheckPlaceMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPlaceMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPlaceMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPlaceMonitorEquality
    target = PlaceMonitorTarget()