"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.placeStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceStorageError
    target = PlaceTarget()