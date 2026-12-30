"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceComparisonEvent
    target = PlaceTarget()