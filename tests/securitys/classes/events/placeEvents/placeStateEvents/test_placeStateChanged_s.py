"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceStateChanged
    target = PlaceTarget()