"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceEqualityChecked
    target = PlaceTarget()