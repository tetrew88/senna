"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeReachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeReachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceReachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceReachable
    target = PlaceTarget()