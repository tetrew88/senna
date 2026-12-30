"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeLost import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeLost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceLost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceLost
    target = PlaceTarget()