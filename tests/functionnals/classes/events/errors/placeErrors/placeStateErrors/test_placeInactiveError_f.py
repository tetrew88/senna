"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceInactiveError
    target = PlaceTarget()