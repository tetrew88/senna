"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeResponseNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeResponseNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceResponseNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceResponseNormalized
    target = PlaceTarget()