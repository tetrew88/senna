"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceLocked
    target = PlaceTarget()