"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.placeOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceOperationError
    target = PlaceTarget()