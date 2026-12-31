"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.failedCheckPlaceMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceMonitorEquality
    target = PlaceMonitorTarget()