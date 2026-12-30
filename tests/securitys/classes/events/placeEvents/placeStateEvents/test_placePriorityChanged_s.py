"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlacePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlacePriorityChanged
    target = PlaceTarget()