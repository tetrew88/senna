"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeResponseNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeResponseNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceResponseNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceResponseNormalized
    target = PlaceTarget()