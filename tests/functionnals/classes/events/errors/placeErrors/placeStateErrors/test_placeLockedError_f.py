"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceLockedError
    target = PlaceTarget()