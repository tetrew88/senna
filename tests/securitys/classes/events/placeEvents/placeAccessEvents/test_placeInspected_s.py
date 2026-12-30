"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceInspected
    target = PlaceTarget()