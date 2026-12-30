"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_placePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlacePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlacePriorityChanged
    target = PlaceTarget()