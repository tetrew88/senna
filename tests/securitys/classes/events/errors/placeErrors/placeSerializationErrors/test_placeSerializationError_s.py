"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.placeSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceSerializationError
    target = PlaceTarget()