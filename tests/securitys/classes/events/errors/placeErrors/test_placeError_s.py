"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceError
    target = PlaceTarget()