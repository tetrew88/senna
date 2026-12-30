"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.failedCheckPlaceDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPlaceDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPlaceDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPlaceDiff
    target = PlaceTarget()