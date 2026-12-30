"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceCloned
    target = PlaceTarget()