"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeReachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeReachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceReachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceReachable
    target = PlaceTarget()