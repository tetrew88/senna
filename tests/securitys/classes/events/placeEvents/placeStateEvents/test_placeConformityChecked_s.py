"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceConformityChecked
    target = PlaceTarget()