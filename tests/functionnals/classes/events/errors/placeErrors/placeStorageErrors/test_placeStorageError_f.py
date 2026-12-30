"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.placeStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceStorageError
    target = PlaceTarget()