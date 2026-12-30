"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.placeOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceOperationError
    target = PlaceTarget()