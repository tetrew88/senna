"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeDiscovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDiscovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDiscovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDiscovered
    target = PlaceTarget()