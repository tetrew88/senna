"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceStateError
    target = PlaceTarget()