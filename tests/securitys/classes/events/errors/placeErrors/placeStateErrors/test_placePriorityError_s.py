"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlacePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlacePriorityError
    target = PlaceTarget()