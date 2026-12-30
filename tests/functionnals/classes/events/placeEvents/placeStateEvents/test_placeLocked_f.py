"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceLocked
    target = PlaceTarget()