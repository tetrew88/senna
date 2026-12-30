"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceInspected
    target = PlaceTarget()