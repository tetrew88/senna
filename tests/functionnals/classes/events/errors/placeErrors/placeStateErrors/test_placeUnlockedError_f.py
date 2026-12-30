"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceUnlockedError
    target = PlaceTarget()