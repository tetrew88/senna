"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.failedCheckPlaceEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceEquality
    target = PlaceTarget()