"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceCloned
    target = PlaceTarget()