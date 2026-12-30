"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeUnreachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeUnreachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceUnreachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceUnreachable
    target = PlaceTarget()