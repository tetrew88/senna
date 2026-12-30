"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.failedCheckPlaceEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPlaceEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPlaceEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPlaceEquality
    target = PlaceTarget()