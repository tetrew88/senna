"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceInitialized
    target = PlaceTarget()