"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceDiffChecked
    target = PlaceTarget()