"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDiffChecked
    target = PlaceTarget()