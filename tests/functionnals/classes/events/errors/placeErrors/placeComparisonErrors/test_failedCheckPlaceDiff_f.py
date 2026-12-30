"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.failedCheckPlaceDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceDiff
    target = PlaceTarget()