"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeMeasureChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMeasureChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMeasureChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMeasureChanged
    target = PlaceTarget()