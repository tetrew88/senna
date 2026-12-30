"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.incompatiblePlaceComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatiblePlaceComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatiblePlaceComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatiblePlaceComparison
    target = PlaceTarget()