"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceComparisonEvent
    target = PlaceTarget()