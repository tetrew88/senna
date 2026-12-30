"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceReadOnlyError
    target = PlaceTarget()