"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeSlow import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeSlow_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceSlow

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceSlow
    target = PlaceTarget()