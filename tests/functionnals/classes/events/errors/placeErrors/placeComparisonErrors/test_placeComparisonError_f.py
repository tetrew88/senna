"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.placeComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceComparisonError
    target = PlaceTarget()