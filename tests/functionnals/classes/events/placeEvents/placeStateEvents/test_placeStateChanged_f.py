"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceStateChanged
    target = PlaceTarget()