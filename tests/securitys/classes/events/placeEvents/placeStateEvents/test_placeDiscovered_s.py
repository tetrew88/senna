"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeDiscovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeDiscovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceDiscovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceDiscovered
    target = PlaceTarget()