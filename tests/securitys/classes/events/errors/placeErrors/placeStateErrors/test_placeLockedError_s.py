"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceLockedError
    target = PlaceTarget()