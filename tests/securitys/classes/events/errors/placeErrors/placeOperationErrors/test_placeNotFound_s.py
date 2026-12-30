"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.placeNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceNotFound
    target = PlaceTarget()