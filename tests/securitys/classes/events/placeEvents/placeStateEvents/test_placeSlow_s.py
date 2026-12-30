"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeSlow import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeSlow_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceSlow

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceSlow
    target = PlaceTarget()