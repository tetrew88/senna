"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.placeSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceSerializationError
    target = PlaceTarget()