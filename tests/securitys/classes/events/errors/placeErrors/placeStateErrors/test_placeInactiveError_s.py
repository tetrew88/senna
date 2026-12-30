"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceInactiveError
    target = PlaceTarget()