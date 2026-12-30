"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceUnlocked
    target = PlaceTarget()