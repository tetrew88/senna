"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceInitialized
    target = PlaceTarget()