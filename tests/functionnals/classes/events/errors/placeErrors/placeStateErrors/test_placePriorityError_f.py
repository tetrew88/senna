"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlacePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlacePriorityError
    target = PlaceTarget()