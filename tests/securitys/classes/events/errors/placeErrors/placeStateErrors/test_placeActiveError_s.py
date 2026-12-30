"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceActiveError
    target = PlaceTarget()