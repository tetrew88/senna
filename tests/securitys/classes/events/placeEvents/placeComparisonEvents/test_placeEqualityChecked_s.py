"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceEqualityChecked
    target = PlaceTarget()