"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceActiveError
    target = PlaceTarget()