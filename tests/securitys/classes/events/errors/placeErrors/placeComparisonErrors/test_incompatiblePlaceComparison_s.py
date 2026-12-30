"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.incompatiblePlaceComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatiblePlaceComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatiblePlaceComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatiblePlaceComparison
    target = PlaceTarget()