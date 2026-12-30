"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.placeComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceComparisonError
    target = PlaceTarget()