"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceUnlocked
    target = PlaceTarget()