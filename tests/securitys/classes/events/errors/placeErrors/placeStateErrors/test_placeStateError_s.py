"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceStateError
    target = PlaceTarget()