"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceExpired
    target = PlaceTarget()