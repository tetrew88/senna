"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceLost
    target = PlaceTarget()