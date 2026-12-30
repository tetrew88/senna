"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDimensionsChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeDimensionsChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceDimensionsChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceDimensionsChanged
    target = PlaceTarget()